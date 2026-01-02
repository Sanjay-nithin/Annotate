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

- Download CLIP model and convert it into openVINO format and generate embeddings for the images and store them in the embeddings/ and models/ directory
```bash
# Select the venv kernel
# Run embed_cluster.ipynb
```
This will download the CLIP model convert it to openVINO format for efficient model usage in CPU, normalize and generate embeddings for the images in the images/ directory and visualize the embeddings stored in the vector index using **FAISS** and start the initial clustering using **HDBSCAN** and store the cluster's centroids in cluster_centroids.pkl

- Then in meta_cluster.ipynb we perform the final clustering by merging the centroids derived from the micro clustering/initial clustering and store the meta cluster results in final_clusters.pkl
```bash
# Run meta_cluster.ipynb
```

- Then we need to select representative samples from each meta clusters to annotate them with AI assist for that we use **Density-Structure-Uncertainty (DSU)** and store the results in the representative_samples/ directory
```bash
# Run representative_selection.ipynb
```

- Then annotate the sample data using CLIP model after generating the text prompts from the labels given by the user and store the results in annotations/ folder
```bash
# Run AI_Annotations.ipynb
```

- Then the final part to label the rest of the dataset and store the final labelled dataset and perform error analysis by extracting ground level truth(actual labels) from the archive/ folder to check how accurately our pipeline performed to annotate the data and store the report and final labels in final_labels/ folder
```bash
# Run label_remaining_dataset.ipynb
```

- Then test and config the threshold

## Remaining Works
- Add some sort of learning loop and in each step do something to reduce the error rate and make the annotation better
- Test with multiple different unstructured IMAGE dataset 
- Web app 