# Application slot (real-world demo + your full-stack project)

Planned: a side-by-side demo of the dense vs pruned model on a low-cost device (suggested task: plant-leaf disease detection, public PlantVillage data).

Suggested structure (add as you build):
```
app/
├── model/        exported pruned model (ONNX) + the dense reference + a metrics.json written by cnn/deploy_bench.py
├── api/          inference service (FastAPI / Flask / Django) that loads the ONNX model
├── web/          front-end (upload an image, show prediction, latency, model size, dense vs pruned)
└── README.md
```
Rules: commit only small exported models (<50 MB); large checkpoints go to GitHub Releases / Drive. Report latency from `cnn/deploy_bench.py` on the same machine as the demo.
