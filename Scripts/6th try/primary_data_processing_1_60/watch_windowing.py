"""Time-based Watch windowing and wrist-only feature extraction."""

from pathlib import Path

import neurokit2 as nk
import numpy as np
import pandas as pd


ACC_COLUMNS = ["ACC_x", "ACC_y", "ACC_z"]
STAT_NAMES = ["mean", "std", "min", "max"]


def watch_feature_columns():
    columns = [
        f"{signal}_{stat}"
        for signal in [*ACC_COLUMNS, "net_acc"]
        for stat in STAT_NAMES
    ]
    for axis in ACC_COLUMNS:
        for stat in ["std", "abs_integral", "peak_freq"]:
            columns.extend(
                [f"ACC_sub_{axis}_{stat}_mean", f"ACC_sub_{axis}_{stat}_std"]
            )
    columns.append("ACC_subwindow_count")
    columns.append("net_acc_abs_integral")
    for axis in ACC_COLUMNS:
        columns.extend([f"{axis}_abs_integral", f"{axis}_peak_freq"])
    for signal in ["EDA", "EDA_SCR", "EDA_SCL"]:
        columns.extend(f"{signal}_{stat}" for stat in STAT_NAMES)
    columns.extend(["EDA_slope", "EDA_drange"])
    columns.extend(f"TEMP_{stat}" for stat in STAT_NAMES)
    columns.extend(["TEMP_drange", "TEMP_slope"])
    return columns


def _read_sensor(frame, sensor_type, value_columns, output_columns, start_ms):
    rows = frame.loc[frame["SensorType"].eq(sensor_type), ["Timestamp", *value_columns]].copy()
    if rows.empty:
        raise ValueError(f"Missing required sensor type: {sensor_type}")

    rows["Timestamp"] = pd.to_numeric(rows["Timestamp"], errors="coerce")
    for source_column in value_columns:
        rows[source_column] = pd.to_numeric(rows[source_column], errors="coerce")
    rows = rows.dropna(subset=["Timestamp", *value_columns])
    if rows.empty:
        raise ValueError(f"No valid samples for sensor type: {sensor_type}")

    rows = (
        rows.groupby("Timestamp", as_index=False, sort=True)[value_columns]
        .mean()
        .sort_values("Timestamp")
        .reset_index(drop=True)
    )
    rows = rows.rename(columns=dict(zip(value_columns, output_columns)))
    rows["elapsed_s"] = (rows["Timestamp"].to_numpy(dtype=float) - start_ms) / 1000.0
    return rows


def _summary(values):
    values = np.asarray(values, dtype=float)
    values = values[np.isfinite(values)]
    if values.size == 0:
        return {name: np.nan for name in STAT_NAMES}
    series = pd.Series(values)
    return {
        "mean": float(series.mean()),
        "std": float(series.std()),
        "min": float(series.min()),
        "max": float(series.max()),
    }


def _slope(values, helper):
    values = np.asarray(values, dtype=float)
    values = values[np.isfinite(values)]
    return float(helper.get_slope(pd.Series(values))) if values.size >= 2 else np.nan


def _dynamic_range(values, helper):
    values = np.asarray(values, dtype=float)
    values = values[np.isfinite(values)]
    if values.size == 0 or np.min(values) == 0:
        return np.nan
    return float(helper.get_dynamic_range(pd.Series(values)))


def _acc_features(values, sample_rate_hz, helper):
    values = np.asarray(values, dtype=float)
    values = values[np.isfinite(values)]
    if values.size < 2:
        return np.nan, np.nan, np.nan
    series = pd.Series(values)
    return (
        float(series.std()),
        float(helper.get_absolute_integral(series)),
        float(helper.get_peak_freq(series, fs=sample_rate_hz)),
    )


def _aggregate_subwindows(
    acc_times,
    acc_values,
    window_start_s,
    window_length_s,
    subwindow_length_s,
    subwindow_shift_s,
    sample_rate_hz,
    gap_threshold_s,
    helper,
):
    subwindow_count = int(
        np.floor(
            (window_length_s - subwindow_length_s) / subwindow_shift_s + 1e-9
        )
    ) + 1
    values = {
        f"{axis}_{stat}": []
        for axis in ACC_COLUMNS
        for stat in ["std", "abs_integral", "peak_freq"]
    }
    valid_subwindow_count = 0
    expected_samples = int(round(sample_rate_hz * subwindow_length_s))

    for index in range(subwindow_count):
        sub_start = window_start_s + index * subwindow_shift_s
        sub_end = sub_start + subwindow_length_s
        left = np.searchsorted(acc_times, sub_start, side="left")
        right = np.searchsorted(acc_times, sub_end, side="left")
        sub_times = acc_times[left:right]
        sub_acc = acc_values[left:right]

        has_regular_coverage = (
            sub_times.size >= max(2, expected_samples - 1)
            and np.max(np.diff(sub_times)) <= gap_threshold_s
        )
        valid_subwindow_count += int(has_regular_coverage)

        for axis_index, axis in enumerate(ACC_COLUMNS):
            std_value, integral_value, peak_value = _acc_features(
                sub_acc[:, axis_index], sample_rate_hz, helper
            )
            values[f"{axis}_std"].append(std_value)
            values[f"{axis}_abs_integral"].append(integral_value)
            values[f"{axis}_peak_freq"].append(peak_value)

    aggregated = {}
    for name, measurements in values.items():
        finite = np.asarray(measurements, dtype=float)
        finite = finite[np.isfinite(finite)]
        aggregated[f"ACC_sub_{name}_mean"] = (
            float(np.mean(finite)) if finite.size else np.nan
        )
        aggregated[f"ACC_sub_{name}_std"] = (
            float(np.std(finite)) if finite.size else np.nan
        )
    aggregated["ACC_subwindow_count"] = subwindow_count
    return aggregated, valid_subwindow_count


def _extract_subject(
    csv_path,
    output_dir,
    window_length_s,
    window_shift_s,
    acc_subwindow_length_s,
    acc_subwindow_shift_s,
    acc_sample_rate_hz,
    eda_sample_rate_hz,
    acc_gap_threshold_s,
    helper,
):
    frame = pd.read_csv(csv_path)
    required = {"Timestamp", "SensorType"}
    missing = required.difference(frame.columns)
    if missing:
        raise ValueError(f"{csv_path.name} is missing columns: {sorted(missing)}")
    frame["Timestamp"] = pd.to_numeric(frame["Timestamp"], errors="coerce")
    if frame["Timestamp"].isna().any():
        raise ValueError(f"{csv_path.name} contains invalid timestamps.")

    session_start = frame.loc[
        frame["SensorType"].eq("SessionStart"), "Timestamp"
    ]
    start_ms = float(session_start.iloc[0]) if not session_start.empty else float(frame["Timestamp"].min())

    acc = _read_sensor(
        frame, "AccelerometerContinuous", ["Value1", "Value2", "Value3"],
        ACC_COLUMNS, start_ms,
    )
    eda = _read_sensor(
        frame, "EdaContinuous", ["Value1"], ["EDA"], start_ms,
    )
    temp = _read_sensor(
        frame, "SkinTemperatureContinuous", ["Value1"], ["TEMP"], start_ms,
    )

    eda_decomposition = nk.eda_phasic(
        nk.standardize(eda["EDA"]), sampling_rate=eda_sample_rate_hz
    )
    eda["EDA_SCR"] = eda_decomposition["EDA_Phasic"].to_numpy(dtype=float)
    eda["EDA_SCL"] = eda_decomposition["EDA_Tonic"].to_numpy(dtype=float)

    acc_times = acc["elapsed_s"].to_numpy(dtype=float)
    acc_values = acc[ACC_COLUMNS].to_numpy(dtype=float)
    acc_gaps = np.diff(acc_times)
    gap_indices = np.flatnonzero(acc_gaps > acc_gap_threshold_s)
    gap_left = acc_times[gap_indices]
    gap_right = acc_times[gap_indices + 1]

    session_end_s = max(
        float(acc_times[-1]),
        float(eda["elapsed_s"].iloc[-1]),
        float(temp["elapsed_s"].iloc[-1]),
    )
    duration_s = session_end_s
    if duration_s < window_length_s:
        candidate_windows = 0
    else:
        candidate_windows = int(
            np.floor((duration_s - window_length_s) / window_shift_s + 1e-9)
        ) + 1

    output_rows = []
    feature_columns = watch_feature_columns()
    for window_index in range(candidate_windows):
        window_start_s = window_index * window_shift_s
        window_end_s = window_start_s + window_length_s
        row = {column: np.nan for column in feature_columns}

        acc_left = np.searchsorted(acc_times, window_start_s, side="left")
        acc_right = np.searchsorted(acc_times, window_end_s, side="left")
        window_acc = acc_values[acc_left:acc_right]
        window_net_acc = np.sqrt(np.sum(np.square(window_acc), axis=1))
        for axis_index, axis in enumerate(ACC_COLUMNS):
            row.update(
                {
                    f"{axis}_{name}": value
                    for name, value in _summary(window_acc[:, axis_index]).items()
                }
            )
        row.update(
            {
                f"net_acc_{name}": value
                for name, value in _summary(window_net_acc).items()
            }
        )

        subwindow_features, valid_subwindow_count = _aggregate_subwindows(
            acc_times, acc_values, window_start_s, window_length_s,
            acc_subwindow_length_s, acc_subwindow_shift_s,
            acc_sample_rate_hz, acc_gap_threshold_s, helper,
        )
        row.update(subwindow_features)
        row["ACC_subwindow_valid_count"] = valid_subwindow_count
        row["ACC_sample_count"] = int(window_acc.shape[0])

        row["net_acc_abs_integral"] = (
            float(helper.get_absolute_integral(pd.Series(window_net_acc)))
            if window_net_acc.size else np.nan
        )
        for axis_index, axis in enumerate(ACC_COLUMNS):
            axis_values = window_acc[:, axis_index]
            row[f"{axis}_abs_integral"] = (
                float(helper.get_absolute_integral(pd.Series(axis_values)))
                if axis_values.size else np.nan
            )
            row[f"{axis}_peak_freq"] = (
                float(helper.get_peak_freq(pd.Series(axis_values), fs=acc_sample_rate_hz))
                if axis_values.size >= 2 else np.nan
            )

        modality_windows = {}
        for name, signal in [("EDA", eda), ("TEMP", temp)]:
            times = signal["elapsed_s"].to_numpy(dtype=float)
            left = np.searchsorted(times, window_start_s, side="left")
            right = np.searchsorted(times, window_end_s, side="left")
            modality_windows[name] = signal.iloc[left:right]
        eda_window = modality_windows["EDA"]
        temp_window = modality_windows["TEMP"]

        for signal_name in ["EDA", "EDA_SCR", "EDA_SCL"]:
            stats = _summary(eda_window[signal_name].to_numpy(dtype=float))
            row.update(
                {f"{signal_name}_{name}": value for name, value in stats.items()}
            )
        row["EDA_slope"] = _slope(eda_window["EDA"], helper)
        row["EDA_drange"] = _dynamic_range(eda_window["EDA"], helper)

        temp_stats = _summary(temp_window["TEMP"].to_numpy(dtype=float))
        row.update({f"TEMP_{name}": value for name, value in temp_stats.items()})
        row["TEMP_drange"] = _dynamic_range(temp_window["TEMP"], helper)
        row["TEMP_slope"] = _slope(temp_window["TEMP"], helper)

        overlapping_gaps = (gap_left < window_end_s) & (gap_right > window_start_s)
        window_gaps = acc_gaps[gap_indices[overlapping_gaps]]
        row["ACC_gap_count"] = int(window_gaps.size)
        row["ACC_max_gap_s"] = float(np.max(window_gaps)) if window_gaps.size else 0.0
        row["ACC_gap_present"] = bool(window_gaps.size)
        row["EDA_sample_count"] = int(len(eda_window))
        row["TEMP_sample_count"] = int(len(temp_window))
        row["TEMP_sparse_window"] = bool(len(temp_window) < 2)
        feature_values = np.asarray([row[column] for column in feature_columns], dtype=float)
        row["model_ready"] = bool(
            np.isfinite(feature_values).all() and not row["ACC_gap_present"]
        )
        row["subject_id"] = csv_path.stem
        row["window_start_seconds"] = window_start_s
        row["window_end_seconds"] = window_end_s
        output_rows.append(row)

    results = pd.DataFrame(output_rows)
    if not results.empty:
        results = results[
            [
                *feature_columns,
                "subject_id",
                "window_start_seconds",
                "window_end_seconds",
                "ACC_sample_count",
                "ACC_subwindow_valid_count",
                "ACC_gap_count",
                "ACC_max_gap_s",
                "ACC_gap_present",
                "EDA_sample_count",
                "TEMP_sample_count",
                "TEMP_sparse_window",
                "model_ready",
            ]
        ]

    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / (
        f"{csv_path.stem}_{window_length_s:g}s_shift{window_shift_s:g}s.pkl"
    )
    results.to_pickle(output_path)
    return results, output_path


def process_watch_directory(
    filtered_dir,
    output_dir,
    window_length_s,
    window_shift_s,
    acc_subwindow_length_s,
    acc_subwindow_shift_s,
    acc_sample_rate_hz,
    eda_sample_rate_hz,
    acc_gap_threshold_s,
    helper,
):
    csv_files = sorted(
        Path(filtered_dir).glob("*.csv"), key=lambda path: path.stem.casefold()
    )
    if not csv_files:
        raise FileNotFoundError(f"No filtered subject CSV files found in {filtered_dir}")

    results_by_subject = {}
    for csv_path in csv_files:
        results, output_path = _extract_subject(
            csv_path, Path(output_dir), window_length_s, window_shift_s,
            acc_subwindow_length_s, acc_subwindow_shift_s,
            acc_sample_rate_hz, eda_sample_rate_hz, acc_gap_threshold_s, helper,
        )
        results_by_subject[csv_path.stem] = results
        ready_count = int(results["model_ready"].sum()) if not results.empty else 0
        gap_window_count = int(results["ACC_gap_present"].sum()) if not results.empty else 0
        sparse_temp_count = int(results["TEMP_sparse_window"].sum()) if not results.empty else 0
        print(
            f"{csv_path.stem}: {len(results)} windows; {ready_count} model-ready; "
            f"{gap_window_count} ACC-gap windows; {sparse_temp_count} sparse-TEMP windows; "
            f"saved {output_path}"
        )
    return results_by_subject
