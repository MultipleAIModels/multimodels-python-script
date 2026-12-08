"""03 -- List the available models.

GET /v1/models returns every model you can call, grouped here by provider.
Use any ``id`` from this list as the ``model`` in the other examples.
Run it with:  python examples/03_list_models.py
"""

from collections import defaultdict

from _client import client

models = client.models.list().data

by_provider = defaultdict(list)
for m in models:
    by_provider[getattr(m, "owned_by", None) or "Other"].append(m.id)

print(f"{len(models)} models available:\n")
for owner, ids in by_provider.items():
    print(owner)
    for model_id in ids:
        print(f"  {model_id}")
    print()
