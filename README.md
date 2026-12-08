# turtlesim_square

一个 ROS 2 Python 包：让 turtlesim 里的小乌龟画出一个正方形。

## 环境要求
- Ubuntu 22.04
- ROS 2 Humble
- turtlesim（由 rosdep 安装）

## 构建
```bash
source /opt/ros/humble/setup.bash
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install
source install/setup.bash
```

## 运行
```bash
ros2 launch turtlesim_square square.launch.py
```

## 测试
```bash
colcon test --packages-select turtlesim_square
colcon test-result --verbose
```

分支、提交与 PR 规则见 CONTRIBUTING.md。
## 干净环境验证

在只装了 ROS 2 Humble 的容器里从零执行：

```bash
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install
colcon test --packages-select turtlesim_square
colcon test-result --verbose
```
