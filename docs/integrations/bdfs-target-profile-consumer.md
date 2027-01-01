# BDFS target-profile consumer

kde-neon-editions consumes the BDFS target-profile contract and retains KDE Neon edition policy. It does not duplicate the BDFS userspace/rootfs builder.

The workflow checks out the exact BDFS contract commit `bc839399ad6fa1a05321cb35d14aaa98cb72e589`, which is also used by the artifact-manifest consumer. It validates the synthetic KDE Neon User profile from that same revision. The profile explicitly records `distribution=kde-neon`, `edition=user`, `base_distribution=ubuntu`, and `base_release=noble`. The Neon channel/release name and the Ubuntu base codename are distinct fields.

The fixture is `source-available-untested` and `metadata-only`. It is not evidence of a built or supported Neon image. This consumer check does not activate APT sources, install keys, refresh package indexes, build an edition, publish artifacts or mutate a host.
