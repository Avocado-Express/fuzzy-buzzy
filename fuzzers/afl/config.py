from ..config import BaseConfig, CoreOption
from pydantic import BaseModel
from pydantic_settings import BaseSettings, PydanticBaseSettingsSource, SettingsConfigDict, TomlConfigSettingsSource
from typing import Tuple, Type


class Sanitisers(BaseModel):
    pass

class Instrumentation(BaseModel):
    pass

class SecondaryOptions(BaseModel):
    pass

class PowerSchedule(BaseModel):
    pass

class TOMLConfig(BaseSettings):
    model_config = SettingsConfigDict(toml_file="config.toml")
    afl: bool

    @classmethod
    def settings_customise_sources(
        cls,
        settings_cls: Type[BaseSettings],
        init_settings: PydanticBaseSettingsSource,
        env_settings: PydanticBaseSettingsSource,
        dotenv_settings: PydanticBaseSettingsSource,
        file_secret_settings: PydanticBaseSettingsSource,
    ) -> Tuple[PydanticBaseSettingsSource, ...]:
        return (TomlConfigSettingsSource(settings_cls),)


class Config(BaseConfig):
    def get_core_requirements() -> CoreOption:
        pass