import sys
import subprocess
import os
import time

def run_tests():
    """执行测试套件"""
    tests = {
        "smoke": ["-m", "smoke"],
        "regression": ["-m", "regression"],
        "login": ["testcases/test_login.py"],
        "cart": ["testcases/test_cart.py"],
        "checkout": ["testcases/test_checkout.py"],
        "all": ["testcases/"]
    }

    test_type = sys.argv[1] if len(sys.argv) > 1 else "all"

    if test_type not in tests:
        print(f"Available test types: {list(tests.keys())}")
        sys.exit(1)

    cmd = ["pytest"] + tests[test_type]
    return subprocess.run(cmd)


if __name__ == "__main__":
    run_tests()
    time.sleep(5)
    os.system("allure generate ./temps -o ./reports --clean")
    #os.system("allure open ./reports")