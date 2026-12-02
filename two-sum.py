"""
Encontra dois números onde soma seja igual ao parametro target.
    Args:
        nums (list[int]): Lista de números inteiros.
        target (int): Valor desejado para a soma.

    Returns:
        list[int]: Índices dos dois elementos onde a soma é igual a target
"""

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):

                if nums[i] + nums[j] == target:
                    return [i, j]