# TODO: your simulation's name

<!-- Sim Jam entry. Replace every TODO. Judges score "can a developer who has
     never seen this run it?" from this file alone. -->

TODO: two or three sentences. What is the scene, what does the robot do, and
what does a passing run look like?

- Simulator: MuJoCo on a laptop
- Module: `hackathons:alex-w`
- Team: TODO
- Video: TODO

## Run it

<!-- For a stranger with a Viam account and nothing else. -->

1. Create a machine in the Hackathons org, location Sim Jam.
2. CONFIGURE tab, JSON view, paste [`machine-configs/mujoco.json`](machine-configs/mujoco.json). Save.
3. Start `viam-server` on this Apple Silicon laptop. MuJoCo runs inside that local server. Do not start a cloud simulation. `viam-server` is already installed here, and another machine is already using `/etc/viam.json`, so do not run the sudo reinstall from the setup page. This machine's cloud credentials live in `~/.viam-alex-w/viam.json` (not in git). Start it with:

```sh
VIAM_HOME=$HOME/.viam-alex-w viam-server -config $HOME/.viam-alex-w/viam.json
```
4. On the LOGS tab, wait for the MuJoCo module's first-run script. The first start downloads about 250 MB and can take several minutes. Lines that say `got stderr` during that install are normal. The world is ready after a log line for `first run script succeeded`, then `sim-world`, `pick-arm`, `scene-cam`, and the local `hackathons:alex-w` module start. Later starts take seconds.

`machine-configs/mujoco.json` points the control module at a local executable, `/Users/alexweiner/Projects/viam-sim-jam/dist/main`, because `hackathons:alex-w` is not registered yet. Build that binary with `./setup.sh && ./build.sh` before saving the config. After `viam module create` and a cloud release, replace that local entry with:

```json
{
  "type": "registry",
  "name": "hackathons_alex-w",
  "module_id": "hackathons:alex-w",
  "version": "latest"
}
```

## Run the task

Send these to the `simjam-test` service (CONFIGURE tab, the service's DoCommand box):

| Command | Returns |
| --- | --- |
| `{"command": "reset"}` | `{"reset": true}` |
| `{"command": "run"}` | `{"passed": true or false, "summary": "...", "metrics": {...}}` |
| `{"command": "status"}` | The last `run` result |

TODO: what `run` does and how it decides pass or fail. The task itself is `run_task` in [`src/models/simjam_test.py`](src/models/simjam_test.py).

## What can go wrong

TODO

## Assets

<!-- Meshes, USD files, textures: source and license for each. Large files
     stay out of Git; link them. -->

TODO

## Develop

| Do | Command, from this directory |
| --- | --- |
| Rename the module (once, first) | `python3 scripts/rename.py <your-module>` |
| Register the module (once) | `viam module create --name <your-module> --public-namespace hackathons`, then `viam module update` |
| Publish a version | `viam module build start --version 0.0.1 --from-source --wait` |
| Hot reload onto one machine | `viam module reload --part-id <part id>` |
| Build locally | `./setup.sh && ./build.sh` |

## License

Apache-2.0. See [LICENSE](LICENSE).
