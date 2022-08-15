import os
import sys
import time
import argparse
import multiprocessing as mp
import subprocess

sys.path.append(os.getcwd() + '/snoop')
sys.path.append(os.getcwd() + '/compressed-sensing')

import top_snoop
import detect
from recorder import record

if __name__=='__main__':
    # 解析参数
    configure = top_snoop.parse_args()

    argv = sys.argv
    argv[0] = "./snoop/top_snoop.py"
    argv.insert(0, "python3")
    subprocess.run(args=argv)
    time.sleep(1000)

    # 上一次检测到的最后一行
    last = [0, 0, 0]
    while True:
        time.sleep(configure['detect_interval'])
        if not configure['snoop_cpu'] is None:
            detect.detect("csv/cpu.csv", configure['outcomepath'] + "/csv/cpu.csv", last[0])
            record(configure['outcomepath'] + "/log/cpu.log", configure['outcomepath'] + "/csv/cpu.csv", "csv/cpu.csv", last[0])
        if not configure['snoop_mem'] is None:
            detect.detect("csv/mem.csv", configure['outcomepath'] + "/csv/mem.csv", last[1])
            record(configure['outcomepath'] + "/log/mem.log", configure['outcomepath'] + "/csv/mem.csv", "csv/mem.csv", last[1])
        if not configure['snoop_network'] is None:
            detect.detect("csv/net.csv", configure['outcomepath'] + "/csv/net.csv", last[2])
            record(configure['outcomepath'] + "/log/net.log", configure['outcomepath'] + "/csv/net.csv", "csv/net.csv", last[2])

        last[0] = len(open("csv/cpu.csv", 'r').readlines())
        last[1] = len(open("csv/mem.csv", 'r').readlines())
        last[2] = len(open("csv/net.csv", 'r').readlines())
