Mon Projet Netmiko
git add
git commit -m 
git log 

git checkout -b feature/netmiko
nano main.py

git add main.py interfaces.txt
git commit -m

git checkout main
git merge feature/netmiko

git remote add origin https://github.com/zeedkeee/awididi-mohamed-netmiko.git

git branch -M main
git push -u origin main

git fetch origin
git checkout -b feature/salut origin/feature/salut


git add main.py
git commit -m "Ajout de la fonction dire_salut"


git push origin feature/salut


Compare & Pull Request




Merge Pull Request


git checkout main
git pull origin main
