"""Print what the model cards say about licence and base model (read-only)."""
from huggingface_hub import hf_hub_download, model_info
for rid in ["african-low-resource/omnivoice-amharic", "Lab-et/omnivoice-amharic", "k2-fsa/OmniVoice", "k2-fsa/OmniVoice-Emilia"]:
    print("=" * 20, rid)
    try:
        info = model_info(rid)
        cd = info.card_data.to_dict() if info.card_data else {}
        print("card licence:", cd.get("license"), "| licence_name:", cd.get("license_name"), "| base_model:", cd.get("base_model"), "| datasets:", cd.get("datasets"))
        p = hf_hub_download(rid, "README.md")
        txt = open(p, encoding="utf-8").read()
        for i, line in enumerate(txt.splitlines()):
            if any(w in line.lower() for w in ("licen", "commercial", "base model", "base_model", "fine-tun", "finetun", "trained on", "dataset", "emilia", "cc-by", "cc by")):
                print(f"  {i}: {line[:220]}")
    except Exception as e:
        print("  could not read:", type(e).__name__, str(e)[:200])
# rerun
