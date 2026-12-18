
from huggingface_hub import model_info

model_name = "deepseek-ai/DeepSeek-V4.1-Flash"

info = model_info(
    model_name,
    expand="inferenceProviderMapping"
)

print("Model:", model_name)
print("\nProvider Mapping:")

mapping = info.inference_provider_mapping

if not mapping:
    print("No Inference Providers available for this model.")

else:
    for provider in mapping:
        print(provider)
