# UnlimitedBD Blender Frame Scheduler

Created and owned by Shoukhin.

Allocate contiguous animation-frame ranges to explicitly eligible render workers using declared throughput weights and bounded capacity.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Run the included synthetic example.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Inclusive start/end frames, declared worker rates, availability and maximum assigned frames.

Output: Deterministic contiguous frame ranges with assigned counts, unassigned count, and estimated duration from supplied rates.

Limitations: Offline scheduling only; no GPU probes, remote execution, queue submission or verified performance predictions. Declared rates are supplied by operator. No automatic TrueNAS activation.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Blender #RenderFarm #Scheduler #Animation #DistributedRendering #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
