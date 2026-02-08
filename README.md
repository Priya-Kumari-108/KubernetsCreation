 Kubernetes Deployment using Minikube

 Project Title
Deployment of Flask Frontend and Express Backend with MongoDB on Kubernetes (Minikube)


Project Description
This project demonstrates how to deploy a containerized Flask frontend and Express.js backend with MongoDB using Kubernetes on a local Minikube cluster.

The application is built using Docker and deployed using Kubernetes Deployments and Services.


 Technologies Used

- Docker
- Kubernetes
- Minikube
- Flask (Python)
- Express.js (Node.js)
- MongoDB
- Mongo Express
- GitHub
- Linux (Ubuntu)


Project Structure


KubernetsCreation/
│
├── basic-app-for-kubernets/
│ ├── backend/
│ ├── frontend/
│ └── Dockerfiles
│
├── k8s/
│ ├── backend.yaml
│ ├── frontend.yaml
│ ├── mongo.yaml
│ └── mongo-express.yaml
│
├── Screenshot/
│ └── Deployment Screenshots
│
├── notes.txt
└── README.md


Step 1: Install Prerequisites

Make sure the following are installed:

- Docker
- kubectl
- Minikube
- Git

Check using:

```bash
docker --version
kubectl version --client
minikube version
git --version


minikube start
minikube status
kubectl apply -f k8s/
kubectl get pods
kubectl get deployments
kubectl get svc
kubectl port-forward svc/priya-frontend 5000:80
kubectl port-forward svc/mongo-express 8081:8081
minikube dashboard


Output

All Kubernetes pods are running successfully.

Frontend and backend are connected properly.

MongoDB database is working.

Data is stored and viewed using Mongo Express.

Application is accessible locally.


