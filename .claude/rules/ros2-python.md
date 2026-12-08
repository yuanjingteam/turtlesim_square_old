---
paths:
  - "src/turtlesim_square/turtlesim_square/**/*.py"
  - "src/turtlesim_square/test/**/*.py"
---

# ROS 2 Python 规则

- 使用 rclpy 的 Node 和标准 ROS 2 消息类型。
- 参数校验统一放在 square_parameters.py。
- 运动状态切换要能在不接 ROS 图的情况下测试。
- 运行时节点用 logger，不要用 print()。
- 正方形画完后发布零速度 Twist。
- 测试要覆盖非法参数和角度归一化。