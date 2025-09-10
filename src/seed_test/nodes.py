import os
import torch
from inspect import cleandoc
from PIL import Image
from PIL import ImageOps
import numpy as np
#import sys, os
#scriptPath = os.path.realpath(os.path.dirname(r"C:\Users\AdminI9\Desktop\ComfyUI\ComfyUI\custom_nodes\comfyui-impact-pack\modules\impact"))
#os.chdir(scriptPath)
#sys.path.append("../common")
from impact import hooks
from impact import hooks2
from impact import core
from impact import utils

import folder_paths
import nodes

class Seed_test222:
    schedules = ["simple"]

    @classmethod
    def INPUT_TYPES(s):
        return {"required": {
                     "schedule_for_cycle": (s.schedules,),
                     "target_denoise": ("FLOAT", {"default": 0.3, "min": 0.0, "max": 1.0, "step": 0.01}),
                     "step_seed": ("INT", {"default": 1, "min": 1, "max": 10, "step": 1}),
                    },
                }

    RETURN_TYPES = ("DETAILER_HOOK",)
    FUNCTION = "doit"

    CATEGORY = "Amor"

    def doit(self, schedule_for_cycle, target_denoise, step_seed):
        hook = hooks2.SimpleDetailerDenoiseSchedulerHook222(target_denoise, step_seed)
        return (hook, )

    """
        The node will always be re executed if any of the inputs change but
        this method can be used to force the node to execute again even when the inputs don't change.
        You can make this node return a number or a string. This value will be compared to the one returned the last time the node was
        executed, if it is different the node will be executed again.
        This method is used in the core repo for the LoadImage node where they return the image hash as a string, if the image hash
        changes between executions the LoadImage node is executed again.
    """
    #@classmethod
    #def IS_CHANGED(s, image, string_field, int_field, float_field, print_to_screen):
    #    return ""

class ImageSenderPS222:
    @classmethod
    def INPUT_TYPES(s):
        return {"required": {
                     "images": ("IMAGE",),
                     "image": ("STRING", {"default": ""}),                     
                     "image_path": ("STRING", {"default": ""}),
                     "send_PS": ("BOOLEAN", {"default": False}),
                     #"step_seed": ("INT", {"default": 1, "min": 1, "max": 10, "step": 1}),
                    },
                "hidden": {"unique_id": "UNIQUE_ID", "extra_pnginfo": "EXTRA_PNGINFO"},                    
                }
    
    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "doit3"

    CATEGORY = "Amor"

    def __init__(self):
        super().__init__()
        self.output_dir = folder_paths.get_temp_directory()
        self.type = "temp"
        self.prev_hash = None

    @staticmethod
    def load_image(pb_id):
        is_fail = False
        if pb_id not in core.preview_bridge_image_id_map:
            is_fail = True

        image_path, ui_item = core.preview_bridge_image_id_map[pb_id]

        if not os.path.isfile(image_path):
            is_fail = True

        if not is_fail:
            i = Image.open(image_path)
            i = ImageOps.exif_transpose(i)
            image = i.convert("RGB")
            image = np.array(image).astype(np.float32) / 255.0
            image = torch.from_numpy(image)[None,]

            if 'A' in i.getbands():
                mask = np.array(i.getchannel('A')).astype(np.float32) / 255.0
                mask = 1. - torch.from_numpy(mask)
            else:
                mask = torch.zeros((64, 64), dtype=torch.float32, device="cpu")
        else:
            image = utils.empty_pil_tensor()
            mask = torch.zeros((64, 64), dtype=torch.float32, device="cpu")
            ui_item = {
                "filename": 'empty.png',
                "subfolder": '',
                "type": 'temp'
            }

        return image, mask.unsqueeze(0), ui_item

    def doit3(self, images, image, send_PS, unique_id, extra_pnginfo, image_path):
        need_refresh = False

        if unique_id not in core.preview_bridge_cache:
            need_refresh = True

        elif core.preview_bridge_cache[unique_id][0] is not images:
            need_refresh = True

        if not need_refresh:
            pixels, mask, path_item = ImageSenderPS222.load_image(image)
            image = [path_item]

        else:
            mask = None
            if mask is None:
                mask = torch.zeros((64, 64), dtype=torch.float32, device="cpu")
                res = nodes.PreviewImage().save_images(images, filename_prefix="imageSender222/IS-", prompt="", extra_pnginfo=extra_pnginfo) 

            image2 = res['ui']['images']
            pixels = images
            path = os.path.join(folder_paths.get_temp_directory(), 'imageSender222', image2[0]['filename'])
            core.set_previewbridge_image(unique_id, path, image2[0])
            core.preview_bridge_image_id_map[image] = (path, image2[0])
            core.preview_bridge_image_name_map[unique_id, path] = (image, image2[0])
            core.preview_bridge_cache[unique_id] = (images, image2)

            image = image2

            result = pixels, mask


        if send_PS==True:
            from comfy_execution.graph import ExecutionBlocker
            result=ExecutionBlocker(None)

        self.INPUT_TYPES["image_path"].value='bubu'

        return {
            "ui": {"images": image,
                   #"image_path": image[0]['filename']
                  },
            "result": result,
        }                 
        #return (result,)
        

