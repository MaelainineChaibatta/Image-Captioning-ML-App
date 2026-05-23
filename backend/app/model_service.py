#######################################################################################
    # Import libraries!
#######################################################################################
import torch 
from PIL import Image
from transformers import AutoProcessor ,AutoModelForCausalLM

#######################################################################################
    # This is a Florence class that takes an image and it returns a caption to discribe 
    # the content of the given image! 
#######################################################################################
class FlorenceCaptioner():

    def __init__(self):
        self.model_id = "microsoft/Florence-2-base" 
        self.device = "cuda:0" if torch.cuda.is_available() else "cpu"
        self.dtype = torch.float16 if torch.cuda.is_available() else torch.float32 
        print(f"Loading model on : {self.device}")

        self.model = AutoModelForCausalLM.from_pretrained(
            self.model_id ,
            torch_dtype = self.dtype ,
            trust_remote_code = True  
        ).to(self.device)

        self.processor = AutoProcessor.from_pretrained(
            self.model_id ,
            trust_remote_code = True          
        )
    
    def generate_caption(self ,image:Image.Image ,detail_level:str = "detailed")->str:
        prompts = {
            "short":"<CAPTION>" ,
            "detailed":"<DETAILED_CAPTION>",
            "very_detailed": "<MORE_DETAILED_CAPTION>"
        }

        task_prompt = prompts.get(detail_level ,"<DETAILED_CAPTION>")
        inputs = self.processor(
            text = task_prompt ,
            images = image ,
            return_tensors = "pt" ,
        ).to(self.device ,self.dtype)

        generated_id = self.model.generate(
            input_ids = inputs["input_ids"] ,
            pixel_values = inputs["pixel_values"] ,
            max_new_tokens = 256 ,
            num_beams = 3 ,
            do_sample = False 
        )
    