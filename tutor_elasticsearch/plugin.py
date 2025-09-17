import os
import secrets
from glob import glob
from pathlib import Path
from typing import Literal

import importlib_resources
from tutor import hooks
from tutor.__about__ import __version_suffix__

from .__about__ import __version__
from .utils import is_docker_rootless

# Handle version suffix in nightly mode, just like tutor core
if __version_suffix__:
    __version__ += "-" + __version_suffix__

HERE = Path(__file__).resolve().parent

hooks.Filters.CONFIG_DEFAULTS.add_items(
    [
        ("ELASTICSEARCH_DOCKER_IMAGE", "docker.io/elasticsearch:7.17.13"),
        ("ELASTICSEARCH_HOST", "elasticsearch"),
        ("ELASTICSEARCH_PORT", 9200),
        ("ELASTICSEARCH_SCHEME", "http"),
        ("ELASTICSEARCH_HEAP_SIZE", "1g"),
    ]
)

hooks.Filters.CONFIG_UNIQUE.add_items(
    [
    ]
)

# Add the "templates" folder as a template root
# hooks.Filters.ENV_TEMPLATE_ROOTS.add_item(
#     str(importlib_resources.files("tutor_elasticsearch") / "templates")
# )
# Template variables
hooks.Filters.ENV_TEMPLATE_VARIABLES.add_item(
    ("is_docker_rootless", is_docker_rootless),
)

# Load patches from files
for path in glob(str(importlib_resources.files("tutor_elasticsearch") / "patches" / "*")):
    with open(path, encoding="utf-8") as patch_file:
        hooks.Filters.ENV_PATCHES.add_item((os.path.basename(path), patch_file.read()))
