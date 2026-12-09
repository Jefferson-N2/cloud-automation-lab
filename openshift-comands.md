```sh
wget https://mirror.openshift.com/pub/openshift-v4/clients/ocp/stable/openshift-client-linux.tar.gz

```
```sh 
tar -xvf openshift-client-linux.tar.gz
```

```sh 
sudo install -m 755 oc /usr/local/bin/oc
```

```sh 
oc version --client
```
```sh 
oc apply -f n yamls
```
```sh 
export K8S_NAMESPACE="vm-alumno-26"
envsubst '${K8S_NAMESPACE}' < k8s/configmap.yaml | microk8s kubectl apply -f -
```
