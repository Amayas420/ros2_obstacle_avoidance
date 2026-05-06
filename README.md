# 🤖 ROS2 Mobile Robot - Obstacle Avoidance

## 📌 Description

Ce projet implémente un robot mobile autonome utilisant **ROS2** et **TurtleBot3** dans l’environnement **Gazebo**.
Le robot est capable de détecter les obstacles et d’adapter son mouvement pour les éviter automatiquement.

---

## 🧰 Technologies utilisées

* ROS2 (distribution Jazzy / Humble)
* TurtleBot3
* Gazebo
* Python (nœud ROS2)
* Linux (Ubuntu)

---

## 📁 Structure du projet

```
ws_mobile/
├── src/
│   └── simple_robot/
│       ├── simple_robot/
│       │   └── avoid.py
│       ├── package.xml
│       └── setup.py
├── build/        # ignoré (généré)
├── install/      # ignoré (généré)
├── log/          # ignoré (généré)
```

---

## ⚙️ Installation

### 1. Cloner le projet

```bash
git clone https://github.com/mizanidounia888-dev/ws_mobile.git
cd ws_mobile
```

### 2. Compiler le workspace

```bash
colcon build
```

### 3. Sourcer ROS2

```bash
source install/setup.bash
```

---

## 🚀 Lancer le projet

### Terminal 1 — Lancer Gazebo

```bash
cd ~/ws_mobile
source install/setup.bash
export TURTLEBOT3_MODEL=burger
export LIBGL_ALWAYS_SOFTWARE=1
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
```

---

### Terminal 2 — Lancer le nœud

```bash
cd ~/ws_mobile
source install/setup.bash
ros2 run simple_robot avoid
```

---

### Terminal 3 — Vérification

```bash
ros2 topic echo /cmd_vel
````



## 🧠 Fonctionnement

Le nœud `avoid.py` :

* Lit les données du capteur (Lidar)
* Détecte les obstacles proches
* Publie des commandes de vitesse (`/cmd_vel`)
* Permet au robot de tourner ou avancer selon la situation



## 📸 Résultat attendu

* Le robot se déplace dans Gazebo
* Il évite automatiquement les obstacles
* Aucun contrôle manuel nécessaire


