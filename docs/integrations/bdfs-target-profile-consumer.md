# BDFS target-profile consumer

kde-neon-editions consumes the BDFS target-profile contract and retains KDE Neon edition policy. It does not duplicate the BDFS userspace/rootfs builder.

The workflow checks out BDFS contract commit `94c6f8e810a2c6731e8f91662789094577621e53` and validates a synthetic KDE Neon User profile. The profile explicitly records `distribution=kde-neon`, `edition=user`, `base_distribution=ubuntu`, and `base_release=noble`. The Neon channel/release name and the Ubuntu base codename are distinct fields.

The fixture is `source-available-untested` and `metadata-only`. It is not evidence of a built or supported Neon image. This consumer check does not activate APT sources, install keys, refresh package indexes, build an edition, publish artifacts or mutate a host.
