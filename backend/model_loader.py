import torch
from model import *
from utils import *
import os
import gdown
# ------------------------------------------------------------------
# Config
# ------------------------------------------------------------------
MODEL_PATH = "models/SE3-PROTACs_final.pt"

if not os.path.exists(MODEL_PATH):
    os.makedirs("models", exist_ok=True)

    gdown.download(
        id="1NSW6PyEeSHriFTTVF8AhiYRicYdaj6-B",
        output=MODEL_PATH,
        quiet=False
    )
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# ------------------------------------------------------------------
# Load model
# ------------------------------------------------------------------
def load_model():
    target_ligand_model = GraphTransformer(num_embeddings=10)
    ligase_ligand_model = GraphTransformer(num_embeddings=10)
    linker_model = GraphTransformer(num_embeddings=10)

    ligase_model = ESMWrapper()
    target_model = ESMWrapper()

    model = Model(
        ligase_ligand_model=ligase_ligand_model,
        ligase_model=ligase_model,
        target_ligand_model=target_ligand_model,
        target_model=target_model,
        linker_model=linker_model,
    )

    ckpt = torch.load(
    MODEL_PATH,
    map_location=DEVICE,
    weights_only=False
    )

    model.load_state_dict(ckpt["model_state_dict"])

    model.to(DEVICE)
    model.eval()
    
    return model

MODEL = load_model()

ESM = ESMEmbedder(
device=str(DEVICE)
)
