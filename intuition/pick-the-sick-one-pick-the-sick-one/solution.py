import random 
def ranking_score(scores, sick):
    # scores: the test's score for each patient, higher = more likely sick
    # sick: 1 if that patient is sick, 0 if healthy
    # return how well the scores rank sick above healthy:
    # 1 = perfect, 0.5 = coin flip, 0 = exactly backwards
    

    sick_people_inds = []
    healthy_people_inds = []
    for i,health in enumerate(sick):
        if health == 1:
            sick_people_inds.append(i)
        else:
            healthy_people_inds.append(i)
    total_pairs_count = len(sick_people_inds) * len(healthy_people_inds)
    correct_ranking_counts = 0 
    for sick_p_i in sick_people_inds:
        for healthy_p_i in healthy_people_inds:
            score_sick = scores[sick_p_i]
            score_healthy = scores[healthy_p_i]
            if score_sick > score_healthy:
                correct_ranking_counts +=1
            elif score_sick == score_healthy:
                correct_ranking_counts+=0.5

    return correct_ranking_counts/total_pairs_count

