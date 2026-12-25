An app has a base language it is written and its libraries , database , other services and environment variables, lets say a Project running in Node JS will run only in Node 16 , but at the same time another project has Node 20 , so its much of a hassle to switch between different node versions , and 
Before Containers to run a app, we had two ways one is setting up a *Bare Metal* and *VM*
- It keeps isolated environment without the VM overhead
- Fast, Cheap and Disposable, ligthweight
- Image is lightweight and universal 

The same image runs identically on my laptop , teamates, EC2, and production server, No More "works on my machine"

in pandas version < 2.0
df.append works fine, but on pandas version 2+
it fails ,


## Getting Started

### Creating a linux container with volume
 nerdctl run --rm `
 -v "D:/docker-volumes:/test"`
 alpine ls -la /test

1. Create and Run a Container
docker create (creates a container )
docker run 

docker run (creates and starts container by default)

2. 

 ### Docker containers

 includes everything needed to run an application: the code, runtime, libraries, environment variables, and system tools. Unlike virtual machines, containers share the host operating system’s kernel, which makes them more efficient and less resource-intensive.

 #### Characteristics

 -> Isolation  - 
 COntainers run in isolated environments they have their own file system , processes and network interfaces 

 -> Lightweight - 
Containers are lightweight because they share host OS kernel instead of each with its own os like VM

-> Portable -
Can run entire application with any machine having its docker

-> Consistent - 
All run in consistent across all stages

### Docker Compose
With Compose, you can describe the entire application stack, including networking, storage, and multiple services, in a single file, making it easy to manage and orchestrate your containers.

Instead of starting each container manually with the docker run command, Docker Compose automates the process using a simple YAML file, known as the docker-compose.yml file