"""
实用工具函数集
"""


def is_prime(n: int) -> bool:
    """判断一个数是否为质数"""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


def gcd(a: int, b: int) -> int:
    """求最大公约数（欧几里得算法）"""
    while b:
        a, b = b, a % b
    return a


def lcm(a: int, b: int) -> int:
    """求最小公倍数"""
    return abs(a * b) // gcd(a, b)


def fibonacci(n: int) -> list[int]:
    """生成前 n 个斐波那契数列"""
    if n <= 0:
        return []
    if n == 1:
        return [0]
    seq = [0, 1]
    for _ in range(2, n):
        seq.append(seq[-1] + seq[-2])
    return seq


def median(nums: list[float]) -> float:
    """计算中位数"""
    if not nums:
        raise ValueError("列表不能为空")
    sorted_nums = sorted(nums)
    n = len(sorted_nums)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2
    return sorted_nums[mid]


if __name__ == "__main__":
    # 简单测试
    print("质数判断:", [is_prime(x) for x in [1, 2, 3, 4, 5, 17, 18]])
    print("最大公约数 gcd(48, 18):", gcd(48, 18))
    print("最小公倍数 lcm(4, 6):", lcm(4, 6))
    print("斐波那契前 10 项:", fibonacci(10))
    print("中位数 [1, 3, 5, 7,9]:", median([1, 3, 5, 7, 9]))
