"""vidkit: a toolkit that makes short vertical videos (D-067, D-068).

The package is a modular monolith of ten modules (see tools/vidkit/docs/SAD.md): core, scene, fx, assets, audio, media, render, qa, niche, project.
Only `project` wires concrete adapters to the modules that need them (D-069).
"""
__version__ = "0.0.1"
