# Fruits

MuJoCo strawberry scene on the Hackathons machine **Fruits**. A UR arm with a Robotiq EPick picks berries from a pool and drops them into two containers until each is near a target weight. The scene, the arm, and the gripper come from registry modules that are not vendored in this repo: `viam-labs:mujoco-sim` and `viam:robotiq-epick`.

The machine part is `cbf3e29e-13f8-4013-b46c-e20f4eceaaf6`. Its current config, with secrets removed, is [`machine/fruits.config.json`](machine/fruits.config.json).

## Modules

| Path | Module | What it does |
| --- | --- | --- |
| repo root | `hackathons:fruits` `0.0.1` | Registry module. Provides the `simjam-test` generic service (`reset`, `run`, `status`). `run_task` is still the template stub. |
| [`modules/pick-service/`](modules/pick-service/) | `hackathons:ea3f46b7-b98b-449c-80f3-1130df292266` | Viam-hosted inline Python module, source revision 34. Resource `code-1`. Picks a detected berry and fills the lighter container. |
| [`modules/container-weights/`](modules/container-weights/) | `hackathons:c8e3ae99-b140-4c97-8f54-1771f6ce3312` | Viam-hosted inline Python module, source revision 3. Resource `container-weights`. Reads both scales in grams and can scatter a random berry split into the containers. |

Each inline directory is a snapshot of the builder file (`src/models/generic_service.py` or `src/models/sensor.py`) plus this template's `meta.json`, `requirements.txt`, `src/main.py`, `setup.sh`, and `build.sh`. The model code is unchanged.

`machine-configs/` is the template sample, now pointed at the registry module `hackathons:fruits` instead of the old Mac-only `hackathons_alex-w` executable. The live part is [`machine/fruits.config.json`](machine/fruits.config.json), which already had no `hackathons_alex-w` entry.

Berry masses disagree. `DEFAULT_BERRIES` in the pick service matches the `sim-world` prop masses (kilograms in the config, grams rounded to 0.1). `BERRY_G` in the sensor is a different integer table, so a `fill_random` plan will not match the scale. Both containers are 50 g (`0.05` kg in the config, `CONTAINER_G` in the sensor).

## Hot reload onto Fruits

From the repo root, cloud-build `hackathons:fruits` and restart it on the part:

```sh
viam module reload --part-id cbf3e29e-13f8-4013-b46c-e20f4eceaaf6
```

The inline modules already have reload enabled on the part. To cloud-build one of the snapshots instead of saving it in the builder:

```sh
viam module reload --part-id cbf3e29e-13f8-4013-b46c-e20f4eceaaf6 --workdir modules/pick-service
viam module reload --part-id cbf3e29e-13f8-4013-b46c-e20f4eceaaf6 --workdir modules/container-weights
```

Build the root module locally with `./setup.sh && ./build.sh`.

## Cut a versioned release

`hackathons:fruits` `0.0.1` is the version pinned on the machine. The next release is a tag with no `v` prefix.

Manual cloud build from this directory:

```sh
viam module build start --version 0.0.2 --from-source --wait
```

Then set that version on the `hackathons_fruits` module entry in the part config.

A GitHub Actions workflow is proposed in [`.github/workflows/viam-build.yml`](.github/workflows/viam-build.yml). It uses `viamrobotics/build-action` and runs when a version tag is pushed. It stays off until that file is on the default branch and the repo has Actions secrets `viam_key_id` and `viam_key_value` (an organization API key for Hackathons, not a key committed here). The workflow publishes the root module only.

```sh
git tag 0.0.2
git push origin 0.0.2
```

## License

Apache-2.0. See [LICENSE](LICENSE).
