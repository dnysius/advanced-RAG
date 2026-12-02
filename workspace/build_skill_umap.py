#!/usr/bin/env python3
# Map our scraped skills.sh descriptions with Sentence Transformers and UMAP.
# Install: python -m pip install -r materials/requirements.txt  (or run 00_setup.ipynb)
# Run:     python build_skill_umap.py  (from workspace/)

import html
import json
from collections import Counter
from pathlib import Path
from textwrap import wrap

import plotly.graph_objects as go
import umap
from sentence_transformers import SentenceTransformer

# 1. Point to our actual scraped JSON and choose where to save the results.
# Team members can change INPUT_FILE to their own copy of the same file.
WORKSPACE = Path(__file__).resolve().parent  # this file lives in workspace/
INPUT_FILE = WORKSPACE / 'rag-ready.jsonl'
OUTPUT_DIR = WORKSPACE / 'skill-umap'
OUTPUT_DIR.mkdir(exist_ok=True)
# Accept either a JSON array (.json) or one record per line (.jsonl).
raw = INPUT_FILE.read_text(encoding='utf-8')
skills = (
    [json.loads(line) for line in raw.splitlines() if line.strip()]
    if INPUT_FILE.suffix == '.jsonl'
    else json.loads(raw)
)
print(f'Loaded {len(skills):,} skills.', flush=True)

# 2. Turn each name and original description into a numerical meaning vector.
# The first run downloads the model from Hugging Face; encoding runs locally.
# No API key is required. The model truncates text beyond its token limit.
# Inferred topic tags are excluded here so they do not influence the map.
texts = [skill['name'] + '\n' + skill['description'] for skill in skills]
model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2', device='cpu')
embeddings = model.encode(
    texts, batch_size=64, show_progress_bar=True, normalize_embeddings=True
)

# 3. Reduce the vectors to two coordinates per skill for plotting.
# n_neighbors controls neighbourhood size; min_dist controls point spacing.
# Cosine compares vector direction; a fixed seed makes reruns more repeatable.
print('Running UMAP...', flush=True)
coordinates = umap.UMAP(
    n_components=2,
    n_neighbors=30,
    min_dist=0.1,
    metric='cosine',
    random_state=42,
    n_jobs=1,
).fit_transform(embeddings)

# 4. Colour by the first inferred topic, grouping less frequent topics together.
# These labels describe the dots; UMAP does not use them to place the dots.
topics = [skill['topic_tags'][0] if skill['topic_tags'] else 'Untagged' for skill in skills]
common_topics = {topic for topic, _ in Counter(topics).most_common(12)}
groups = [topic if topic in common_topics else 'Other topics' for topic in topics]

# 5. Create an interactive plot with descriptions on hover and a topic legend.
# Escape scraped text before displaying it as HTML in the hover labels.
figure = go.Figure()
for group in sorted(set(groups)):
    indices = [i for i, value in enumerate(groups) if value == group]
    figure.add_trace(go.Scattergl(
        x=coordinates[indices, 0].tolist(),
        y=coordinates[indices, 1].tolist(),
        mode='markers',
        name=group,
        text=[
            html.escape(skills[i]['name']) + '<br>'
            + '<br>'.join(html.escape(line) for line in wrap(skills[i]['description'], 85))
            for i in indices
        ],
        hovertemplate='%{text}<extra></extra>',
        marker=dict(size=6, opacity=0.7),
    ))
figure.update_layout(
    title=f'Skills.sh UMAP — {len(skills):,} skills',
    template='plotly_white',
    dragmode='pan',
    xaxis_title='UMAP 1',
    yaxis_title='UMAP 2',
    legend_title='First inferred topic',
)

# 6. Save a standalone HTML map and the original records with their coordinates.
# Open the HTML in a browser: scroll to zoom, drag to pan, click legend to filter.
# Nearby dots suggest similarity; axes and gaps between groups have no fixed meaning.
figure.write_html(
    OUTPUT_DIR / 'skills-umap.html',
    include_plotlyjs=True,
    config=dict(scrollZoom=True, displaylogo=False),
)
points = [
    dict(skill, x=float(xy[0]), y=float(xy[1]))
    for skill, xy in zip(skills, coordinates)
]
(OUTPUT_DIR / 'skills-umap.json').write_text(
    json.dumps(points, ensure_ascii=False, indent=2), encoding='utf-8'
)
print(f"Done. Open {OUTPUT_DIR / 'skills-umap.html'}")