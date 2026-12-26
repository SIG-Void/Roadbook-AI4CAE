从两份碰撞仿真记录计算前 6 ms 内的峰值力和对应时刻。在线文件树提供英文题面、输入数据、参考程序和评分器。

## 在本地复算

解压下方题包，在 `crash-peak` 目录运行以下命令。两条命令只用 Python 标准库。

~~~sh
python3 solution/peak.py > peaks.json
python3 tests/verify.py peaks.json
~~~

## 在 Harbor 中评分

安装 Harbor 0.25.0 并启动 Docker。进入包含 `crash-peak` 文件夹的上级目录。

~~~sh
harbor run -p ./crash-peak -a oracle
harbor run -p ./crash-peak -a nop
~~~

两次容器测试中，参考程序提交的四个数值全部通过，得 1 分。空提交得 0 分。每次运行的 `verifier/checks.json` 记录核对结果。峰值力和时刻的绝对容差分别为 0.01 kN 和 0.0001 ms。[压溃曲线与计算方法](crush.md)

## 题包文件
