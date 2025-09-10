"""Top-level package for seed_test."""
from .src.seed_test.nodes import * 

# A dictionary that contains all nodes you want to export with their names
# NOTE: names should be globally unique
NODE_CLASS_MAPPINGS = {
    "Amor": Seed_test222,
    "Amor2": ImageSenderPS222,
}

# A dictionary that contains the friendly/humanly readable titles for the nodes
NODE_DISPLAY_NAME_MAPPINGS = {
    "Amor": "seed_test222",
    "Amor2": "imageSenderPS222",
}
WEB_DIRECTORY = './js'

__all__ = [
    "NODE_CLASS_MAPPINGS",
    "NODE_DISPLAY_NAME_MAPPINGS",
    "WEB_DIRECTORY",
]

__author__ = """seedComfyTest"""
__email__ = "you@gmail.com"
__version__ = "0.0.1"

#from .src.seed_test.nodes import NODE_CLASS_MAPPINGS
#from .src.seed_test.nodes import NODE_DISPLAY_NAME_MAPPINGS


