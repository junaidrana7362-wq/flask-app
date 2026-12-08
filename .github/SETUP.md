# Setup (one time)

Put the contents of `my_app/` at the **repo root** (app.py, controllers/, models/, templates/, static/, requirements.txt) and this `.github/` folder next to them.

## 1. Docker Hub
1. hub.docker.com -> Account Settings -> Personal access tokens -> create one (Read & Write).
2. The `my_app` repository is created automatically on first push.

## 2. GitHub secrets
Repo -> Settings -> Secrets and variables -> Actions -> New repository secret:
- `DOCKERHUB_USERNAME` - your Docker Hub username
- `DOCKERHUB_TOKEN`    - the access token from step 1

## 3. Kali VM (VMware)
```bash
sudo apt update && sudo apt install -y docker.io curl
sudo systemctl enable --now docker
sudo usermod -aG docker $USER && newgrp docker
```
Then add a self-hosted runner: repo -> Settings -> Actions -> Runners -> New self-hosted runner -> Linux x64.
Run the commands GitHub shows, but when `./config.sh` asks for labels, enter `kali`.
Install it as a service so it survives reboots:
```bash
sudo ./svc.sh install && sudo ./svc.sh start
```

## 4. Deploy
`git push` to `main` -> CI runs -> CD pushes `<user>/my_app:latest` to Docker Hub -> the Kali runner pulls and restarts the container.

Open `http://<kali-vm-ip>:5000` (find the IP with `ip a`; use Bridged or NAT port-forward in VMware to reach it from your host).
