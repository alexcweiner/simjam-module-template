# Pick-and-place service

Viam-hosted inline module `hackathons:ea3f46b7-b98b-449c-80f3-1130df292266`, source revision 34. On the Fruits machine the resource is `code-1` (`rdk:service:generic`).

`src/models/generic_service.py` is the builder file, unchanged. `src/main.py`, `setup.sh`, and `build.sh` are the template packaging around that file so this directory can be built the same way as the repo root. The model class name and `MODEL` triplet are the ones the inline module is registered with.

`run` and `fill` move the arm over the berry camera, pick a detected strawberry, and drop it into the lighter container that is not yet within tolerance of `target_g` (default 300 g). `DEFAULT_BERRIES` is the mesh-volume mass table, in grams, for the legacy knapsack path.

Third-party modules this service depends on (`viam-labs:mujoco-sim`, `viam:robotiq-epick`) are not vendored here.

## Hot reload onto Fruits

From this directory, after the module is registered for cloud build:

```sh
viam module reload --part-id cbf3e29e-13f8-4013-b46c-e20f4eceaaf6 --workdir .
```

Saving the file in the Viam builder still deploys this inline module directly. A cloud reload builds this directory and restarts that module on the part.
