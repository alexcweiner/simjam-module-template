import asyncio

from viam.module.module import Module

from models.sensor import Sensor  # noqa: F401

if __name__ == "__main__":
    asyncio.run(Module.run_from_registry())
