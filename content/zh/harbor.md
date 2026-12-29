压板以 60 km/h 的速度分别压溃壁厚为 2.0 mm 和 2.5 mm 的两根铝方管。题目给出两次仿真的累积冲量记录，要求计算前 6 ms 内各自的峰值力和峰值出现时刻。

<h2 id="在本地复算">从冲量记录计算峰值力</h2>

[下载方管压溃力计算题（ZIP）](../../assets/harbor/crash-peak.zip)。压缩包里有英文题面、输入数据、参考程序和评分器。解压后进入 `crash-peak` 目录，运行以下两条命令。两个脚本仅使用 Python 3 标准库。

~~~sh
python3 solution/peak.py > peaks.json
python3 tests/verify.py peaks.json
~~~

第一条命令运行 `peak.py`，读取 `environment/input/` 中的两份 CSV 文件。程序根据相邻采样点的冲量差和时间差计算每个区间的平均压溃力，取最大值作为峰值力。峰值时刻取这个区间的结束时间。两根方管的结果都写入 `peaks.json`。

第二条命令逐项核对峰值力 `peak_kN` 和时刻 `end_ms`。四项都通过时，终端显示 `"score": 1`。

<h2 id="在-harbor-中评分">用参考答案和空答卷测试评分器</h2>

要在容器中测试评分器，安装 Harbor 0.25.0 并启动 Docker。从 `crash-peak` 退到上一级目录，分别运行参考程序和空提交测试。

~~~sh
harbor run -p ./crash-peak -a oracle
harbor run -p ./crash-peak -a nop
~~~

`oracle` 运行参考程序，得 1 分。`nop` 不提交结果，得 0 分。每次测试的日志目录中，`verifier/checks.json` 记录评分结果。峰值力允许的绝对误差为 0.01 kN，时刻为 0.0001 ms。[压溃曲线与计算方法](crush.md)

<h2 id="题包文件">下载题目、输入数据和评分脚本</h2>
