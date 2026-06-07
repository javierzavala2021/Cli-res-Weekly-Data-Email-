import pandas as pd


def generate_fact_string(df, entity_name):
    """Bake-off version: 300-micron anomaly threshold."""
    entity_data = df.copy()

    if entity_data.empty:
        return f"[ENTITY: {entity_name} | STATUS: NEWLY OFFLINE: Sensor suddenly stopped reporting this week.]"

    entity_data['Sample Time (UTC)'] = pd.to_datetime(entity_data['Sample Time (UTC)'])
    entity_data = entity_data.sort_values('Sample Time (UTC)')

    entity_data['dendro_diff'] = entity_data['Dendrometer (microns)'].diff()
    max_jump = entity_data['dendro_diff'].abs().max()

    if max_jump > 300:
        anomaly_row = entity_data.loc[entity_data['dendro_diff'].abs().idxmax()]
        jump_time = anomaly_row['Sample Time (UTC)'].strftime('%Y-%m-%d %H:%M')
        jump_value = anomaly_row['dendro_diff']

        return (f"[ENTITY: {entity_name} | CRITICAL_ALERT: HARDWARE ANOMALY | "
                f"TIME_OF_EVENT: {jump_time} UTC | MAGNITUDE: {jump_value:+}µm | "
                f"DIAGNOSIS: Physical tampering, device theft, or sensor recalibration detected. "
                f"Data for this period is invalid for biological analysis.]")

    start_time = entity_data['Sample Time (UTC)'].iloc[0].strftime('%Y-%m-%d %H:%M')
    end_time = entity_data['Sample Time (UTC)'].iloc[-1].strftime('%H:%M')
    start_dendro = entity_data['Dendrometer (microns)'].iloc[0]
    end_dendro = entity_data['Dendrometer (microns)'].iloc[-1]
    net_change = end_dendro - start_dendro
    trend = "Increasing (Swelling)" if net_change > 0 else "Decreasing (Shrinking)"

    return (f"[ENTITY: {entity_name} | TIME: {start_time} to {end_time} UTC | "
            f"NET_CHANGE: {net_change:+}µm | TREND: {trend} | STATUS: HEALTHY]")


def analyze_tree_data(df, entity_name):
    """Production version: 50-micron anomaly threshold."""
    if df.empty:
        return f"[ENTITY: {entity_name} | STATUS: NEWLY OFFLINE: Sensor suddenly stopped reporting this week.]"

    entity_data = df.copy()
    entity_data['Sample Time (UTC)'] = pd.to_datetime(entity_data['Sample Time (UTC)'])
    entity_data = entity_data.sort_values('Sample Time (UTC)')

    entity_data['dendro_diff'] = entity_data['Dendrometer (microns)'].diff()
    max_jump = entity_data['dendro_diff'].abs().max()

    if max_jump > 50:
        anomaly_row = entity_data.loc[entity_data['dendro_diff'].abs().idxmax()]
        jump_time = anomaly_row['Sample Time (UTC)'].strftime('%Y-%m-%d %H:%M')
        jump_value = anomaly_row['dendro_diff']
        return (f"[ENTITY: {entity_name} | CRITICAL_ALERT: HARDWARE ANOMALY | "
                f"TIME_OF_EVENT: {jump_time} UTC | MAGNITUDE: {jump_value:+}µm | "
                f"DIAGNOSIS: Physical tampering, device theft, or sensor recalibration detected. "
                f"Data for this period is invalid for biological analysis.]")

    start_time = entity_data['Sample Time (UTC)'].iloc[0].strftime('%Y-%m-%d %H:%M')
    end_time = entity_data['Sample Time (UTC)'].iloc[-1].strftime('%H:%M')
    start_dendro = entity_data['Dendrometer (microns)'].iloc[0]
    end_dendro = entity_data['Dendrometer (microns)'].iloc[-1]
    net_change = end_dendro - start_dendro
    trend = "Increasing (Swelling)" if net_change > 0 else "Decreasing (Shrinking)"

    return (f"[ENTITY: {entity_name} | TIME: {start_time} to {end_time} UTC | "
            f"NET_CHANGE: {net_change:+}µm | TREND: {trend} | STATUS: HEALTHY]")


def extract_fact_strings(self, df, tree_name):
    """
    DEPRECATED: Legacy method from Cell 8. Kept for reference only.
    Not used in the active pipeline. Use analyze_tree_data() or generate_fact_string() instead.
    """
    if df is None or df.empty or 'dendro_um' not in df.columns:
        prev_status = self.memory.get(tree_name, {}).get("status", "unknown")

        if prev_status == "offline":
            status_msg = "STILL OFFLINE: Sensor did not report this week, and was also offline last week."
        else:
            status_msg = "NEWLY OFFLINE: Sensor suddenly stopped reporting this week."

        self.memory[tree_name] = {"status": "offline"}
        return [f"[ENTITY: {tree_name}] [STATUS: {status_msg}]"]

    self.memory[tree_name] = {"status": "reporting"}

    diffs = df['dendro_um'].diff().fillna(0)

    jump_threshold = 200.0
    jumps = diffs[abs(diffs) > jump_threshold]

    jump_note = ""
    if not jumps.empty:
        jump_note = f" [DATA CLEANED: Detected and removed {len(jumps)} severe vertical sensor jump(s)]"

    valid_diffs = diffs[abs(diffs) <= jump_threshold]
    clean_net_growth = valid_diffs.sum()

    clean_timeline = valid_diffs.cumsum() + df['dendro_um'].iloc[0]
    max_shrinkage = clean_timeline.max() - clean_timeline.min()

    if clean_net_growth > 0:
        bio_status = "Normal Diurnal Fluctuations with Positive Net Growth."
    else:
        bio_status = "Water Stress / Negative Net Growth Detected."

    fact_string = (
        f"[ENTITY: {tree_name}] "
        f"[NET GROWTH: {clean_net_growth:.2f} microns] "
        f"[MAX DIURNAL SHRINKAGE: {max_shrinkage:.2f} microns] "
        f"[STATUS: {bio_status}]{jump_note}"
    )

    return [fact_string]
