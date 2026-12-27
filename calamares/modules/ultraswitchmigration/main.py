"""Safe, disabled-by-default Calamares job for migration handoff.

This scaffold deliberately performs no discovery, provisioning, transfer,
restore, shell execution, or network access. The interactive migration view
and authenticated KIM client are separate implementation milestones.
"""


def pretty_name():
    return "Optional desktop migration handoff"


def run():
    import libcalamares

    configuration = libcalamares.job.configuration or {}
    if not configuration.get("enabled", False):
        libcalamares.utils.debug(
            "UltraSwitch migration handoff is disabled; skipping safely."
        )
        return None

    # Fail closed if an operator enables this scaffold before a real backend
    # and interactive consent flow exist. It must never imply migration worked.
    return (
        "Migration handoff is not implemented",
        "Disable the ultraswitchmigration module. The current Calamares module "
        "is a non-operational scaffold; no data has been inspected or moved.",
    )
