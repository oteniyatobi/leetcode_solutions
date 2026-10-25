import queue
import time
import numpy as np
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
import matplotlib.animation as anim
from collections import deque

def time_complexity_visualiser(algorithm, n_min, n_max, n_step):
    times = []
    input_sizes = list(range(n_min, n_max + n_step, n_step))

    plt.ion()
    fig, ax = plt.subplots()
    ax.set_xlabel('Input Size')
    ax.set_ylabel('Running Time (seconds)')
    ax.set_title('Algorithm Time Complexity Visualiser (Live)')
    line, = ax.plot([], [], 'o-')

    for i, n in enumerate(input_sizes):
        start_time = time.time()
        algorithm(n)
        end_time = time.time()
        times.append(end_time - start_time)

        line.set_data(input_sizes[:i + 1], times)
        ax.relim()
        ax.autoscale_view()
        plt.draw()
        plt.pause(0.1)

    plt.ioff()
    plt.show()


def binary_search(n):
    arr = list(range(n))
    target = n - 1
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
def linear_search(n):
    arr = list(range(n))
    target = n - 1
    for i in range(len(arr)):
        if arr[i] == target:
            return i
def bubble_sort(n):
    arr = list(range(n, 0, -1))
    for i in range(len(arr)):
        for j in range(0, len(arr) - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
def nested_loop(n):
    for i in range(n):
        for j in range(n):
            pass

def nested_loop2(n):
   for i in range(n):
        seen = False
        for j in range (n):
            if [i] == [j] and i != j:
               seen = True
               break
        if not seen:
            print(i)

class Solution(object):
    def twoSum(self, nums, target):
        for i in range(len(nums)):
            for j in range(i+1, len(nums)):
                if nums[i] + nums[j] == target:
                    return (i,j)
def twoSum(n):
    nums = list(range(n))
    target = n - 1
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return (i, j)
def linear_search_queue(n):
    queue = deque(range(n))
    target = n - 1
    while queue:
        current = queue.popleft()
        if current == target:
            return current
def nested_loop_queue(n):
    queue = deque(range(n))
    while queue:
        current = queue.popleft()
        for i in range(n):
            for j in range(n):
                if current == i + j:
                    return (i, j)
def linear_search_stacks(n):
    stack = deque(range(n))
    target = n - 1
    while stack:
        current = stack.pop()
        if current == target:
            return current

def nested_loop_stacks(n):
    stack = deque(range(n))
    while stack:
        current = stack.pop()
        for i in range(n):
            for j in range(n):
                if current == i + j:
                    return (i, j)
    



#time_complexity_visualiser(binary_search, 100, 10000, 500)
#time_complexity_visualiser(linear_search, 0, 1000, 1)
#time_complexity_visualiser(bubble_sort, 100, 10000, 100)
#time_complexity_visualiser(nested_loop2, 0, 1000, 1)
#time_complexity_visualiser(nested_loop, 0, 1000, 1)
time_complexity_visualiser(linear_search_queue, 0, 1000, 1)
