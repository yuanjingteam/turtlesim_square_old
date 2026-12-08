# AGENTS.md

## 项目
本仓库只有一个 ROS 2 Humble ament_python 包：turtlesim_square。
它让 turtlesim 里的 turtle1 画出一个正方形。

## 目录地图
- src/turtlesim_square/turtlesim_square/：Python 节点与逻辑
- src/turtlesim_square/launch/：launch 描述文件
- src/turtlesim_square/config/：ROS 参数
- src/turtlesim_square/test/：自动化测试
- .github/：CI 工作流与 PR 模板

## 工程规则
- 动代码前先读 package.xml、setup.py 和相邻的测试。
- ROS 节点的 I/O 与纯运动 / 参数逻辑分开。
- 发布到 /turtle1/cmd_vel（geometry_msgs/msg/Twist）。
- 订阅 /turtle1/pose（turtlesim/msg/Pose）。
- 可调参数写进 config/square.yaml，不要在代码里散落 magic number。
- 行为有变化，必须新增或更新测试。
- 不要提交 build/、install/、log/、bag 和截图。

## 构建与测试
```bash
source /opt/ros/humble/setup.bash
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install
colcon test --packages-select turtlesim_square
colcon test-result --verbose
```

## Git / PR
- 永远不要直接提交到 main。
- 一个功能分支对应一个主题 PR。
- 提交标题用祈使句。
- PR 里附测试证据和回滚说明。
- 不要 approve 自己的 PR。
- 不要绕过失败的测试或 CI。