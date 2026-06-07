MEMORY_FILE = "cli_res_sensor_memory.json"

BAKEOFF_TARGETS = ["P2-T2-Redbud", "P2-T3-Biochar Elm", "P2-T4-Control Elm", "P2-T5-Chinquapin"]

LIVE_TARGETS = [
    "Live Oak 1", "P4-T5-Chinquapin", "P4-T2-Redbud-old", "P4-T3-Biochar Elm",
    "P4-T4-Control Elm", "P1-T2-Redbud", "P1-T3-Biochar Elm", "P5-T3-Biochar Elm",
    "P5-T5-Chinquapin", "P5-T4-Control Elm Not reporting", "P2-T4-Control Elm",
    "P2-T5-Chinquapin", "P2-T3-Biochar Elm", "P2-T2-Redbud", "P5-T2-Redbud",
    "P3-T2-Redbud", "P3-T3-Biochar Elm", "P3-T5-Chinquapin", "P3-T4-Control Elm_recently replaced",
    "JBWS Anacua", "HEB-1-Lacey Oak", "HEB-2-Montezuma Cypress", "HEB-3-Mexican Sycamore",
    "HEB-6-Desert Willow N", "HEB-9-Desert Willow S", "HEB-10-Anacacho S",
    "P1-T4-Control Elm", "Ashe juniper Inf Tree 3", "P1-T5",
    "HEB-5- Roughleaf Dogwood N", "HEB-7-Anacacho N", "Ashe juniper - Unf irrigated",
    "HEB-4-Little Gem Magnolia", "P3-T4-Control Elm", "P5-T4-Control Elm",
    "Ashe juniper Unf tree 1", "Ashe juniper - uneffected tree 2", "A2200",
    "Ashe juniper Inf Tree 1", "P4-T2-Redbud", "P1-T5-Chinquapin"
]

HUMAN_GOLD_STANDARDS = {
    "P2-T2-Redbud": (
        "The system detected a severe data outage for the P2-T2-Redbud. "
        "The device went offline on June 29th and did not resume reporting until Sept 5th. "
        "A technician visit is required to ensure the battery and WiFi signal are stable."
    ),
    "P2-T3-Biochar Elm": (
        "A critical hardware anomaly was detected for the Biochar Elm on Sept 17th. "
        "A vertical drop of over 10,000 microns occurred instantly, indicating "
        "the sensor band was either physically reset, adjusted, or tampered with."
    ),
    "P2-T4-Control Elm": (
        "The Control Elm is exhibiting normal physiological behavior. Telemetry shows "
        "standard diurnal contraction during daylight hours with full nighttime recovery, "
        "indicating high vigor and stable water access."
    )
}
