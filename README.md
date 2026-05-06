# 🤖 ROS2 Mobile Robot - Obstacle Avoidance

## 📌 Description

Ce projet implémente un robot mobile autonome utilisant **ROS2** et **TurtleBot3** dans l’environnement **Gazebo**.
Le robot est capable de détecter les obstacles et d’éviter les collisions automatiquement.

---

## 🧰 Technologies utilisées

* ROS2 (Jazzy / Humble)
* TurtleBot3
* Gazebo
* Python
* Ubuntu Linux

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
├── build/
├── install/
├── log/
```

---

## ⚙️ Installation

### 1. Cloner le projet

```bash
git clone https://github.com/mizanidounia888-dev/ws_mobile.git
cd ws_mobile
```

### 2. Compiler

```bash
colcon build
```

### 3. Sourcer

```bash
source install/setup.bash
```

---

## 🚀 Lancer le projet

### Terminal 1 — Gazebo

```bash
cd ~/ws_mobile
source install/setup.bash
export TURTLEBOT3_MODEL=burger
export LIBGL_ALWAYS_SOFTWARE=1
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
```

### Terminal 2 — Nœud robot

```bash
cd ~/ws_mobile
source install/setup.bash
ros2 run simple_robot avoid
```

### Terminal 3 — Vérification

```bash
ros2 topic echo /cmd_vel
```

---

## 🧠 Fonctionnement

Le script `avoid.py` :

* analyse les données du Lidar
* détecte les obstacles proches
* envoie des commandes de vitesse (`/cmd_vel`)
* permet au robot d’éviter les collisions automatiquement

---

## 📸 Résultat attendu

* Le robot se déplace dans Gazebo
* Il évite les obstacles
* Fonctionnement autonome


