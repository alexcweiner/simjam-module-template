# Container weights

Viam-hosted inline module `hackathons:c8e3ae99-b140-4c97-8f54-1771f6ce3312`, source revision 3. On the Fruits machine the resource is `container-weights` (`rdk:component:sensor`).

`src/models/sensor.py` is the builder file, unchanged. `src/main.py`, `setup.sh`, and `build.sh` are the template packaging around that file. The class name and `MODEL` triplet are the ones the inline module is registered with.

`get_readings` returns each configured scale in grams (`container_1_g`, `container_2_g`) plus a stable flag. `{"command": "fill_random"}` parks the berry props and drops a random in-range split into the two containers. `{"command": "tare"}` tares both scales. `BERRY_G` is the gram table this sensor uses when it plans a fill. It does not match the sim-world prop masses or `DEFAULT_BERRIES` in the pick service.

## Hot reload onto Fruits

From this directory, after the module is registered for cloud build:

```sh
viam module reload --part-id cbf3e29e-13f8-4013-b46c-e20f4eceaaf6 --workdir .
```

Saving the file in the Viam builder still deploys this inline module directly. A cloud reload builds this directory and restarts that module on the part.
