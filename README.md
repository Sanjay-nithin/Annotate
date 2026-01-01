## Setup Guide

- Create a python virtual environment 
```bash
python -m venv venv
venv\Scripts\activate
```
- Download the (https://www.kaggle.com/datasets/vencerlanz09/sea-animals-image-dataste)Sea animals Dataset from kaggle 

- Paste the dataset in datasets/ directory and run the seperateImages.py file
```bash
cd datasets
python seperateImages.py
```

- Next download CLIP model and convert it into openVINO format and generate embeddings for the images and store them in the embeddings/ and models/ directory
```bash
# Select the venv kernel
# Run embed_cluster.ipynb
```
This will download the CLIP model convert it to openVINO format for efficient model usage in CPU and normalize and generate embeddings for the images in the images/ directory and visualize the embeddings stored  in the vector index using **FAISS**

