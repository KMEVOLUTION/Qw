from pathlib import Path
from password import network, decode, THRESHOLD

model = network()
image = decode(Path("C:/source/handout/เสื้อ.png").read_bytes())
print(model(image).item(), model.logit(image).item() >= THRESHOLD)
