def solution(skill, skill_trees):
    answer = 0

    for tree in skill_trees:
        order = ""

        for s in tree:
            if s in skill:
                order += s

        if skill.startswith(order):
            answer += 1

    return answer