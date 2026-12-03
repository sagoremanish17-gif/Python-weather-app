# Simple AI Video Prompt Saver
prompts = []

def add_prompt(title, prompt_text):
    prompts.append({"title": title, "prompt": prompt_text})
    print(f"Saved: '{title}' successfully!\n")

def show_prompts():
    print("--- Saved AI Video Prompts ---")
    for index, item in enumerate(prompts, start=1):
        print(f"{index}. {item['title']}: {item['prompt']}")

# Sample Data
add_prompt("Luxury Car Commercial", "Cinematic 9:16 shot of a vintage car restoration, photorealistic, 4k")
add_prompt("College Drama Scene", "Bollywood style dramatic entrance in college campus, slow motion")

show_prompts()
