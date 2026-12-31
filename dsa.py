
# Linear Search
def search_task(tasks, keyword):

    result = []

    for task in tasks:

        if keyword.lower() in task["title"].lower():
            result.append(task)

    return result


# Bubble Sort
def sort_tasks(tasks):

    tasks = tasks.copy()

    n = len(tasks)

    for i in range(n):

        for j in range(n-i-1):

            if tasks[j]["priority"] > tasks[j+1]["priority"]:

                tasks[j], tasks[j+1] = tasks[j+1], tasks[j]

    return tasks
