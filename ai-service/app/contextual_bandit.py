import math
import random
import numpy

class ContextualBandit:
    def __init__(self):
        self.exploration_weight = 0.5
        self.context_feature_count = 6
        self.outfit_options = {
            "light": [
                "T_SHIRT", "THIN_TROUSERS",
            ],
            "mild":[
                "LONG_SLEEVE_TOP", "LIGHT_JACKET", "THIN_TROUSERS",
            ],
            "cold":[
                "SWEATER", "COAT", "THICK_TROUSERS",
            ],
            "rainy": [
                "SWEATER", "RAINCOAT", "THICK_TROUSERS", "UMBRELLA",
            ],
        }

        self.action_matrices = {}
        self.reward_vectors = {}

        for outfit_code in self.outfit_options:
            self.action_matrices[outfit_code] = numpy.identity(self.context_feature_count)
            self.reward_vectors[outfit_code] = numpy.zeros(self.context_feature_count)



    def create_context_vector(self, recommendation_request):
        temperature_c = recommendation_request.temperature_c
        apparent_temperature_c = recommendation_request.apparent_temperature_c
        humidity_percent = recommendation_request.humidity_percent
        precipitation_probability_percent = recommendation_request.precipitation_probability_percent
        wind_speed_kmh = recommendation_request.wind_speed_kmh

        context_vector = numpy.array(
            [1.0, temperature_c / 40.0, apparent_temperature_c / 40.0, humidity_percent /100.0,
             precipitation_probability_percent / 100.0, wind_speed_kmh /100.0,], dtype=float,
        )

        return context_vector



    def choose_outfit(self, context_vector):
        if len(context_vector) != self.context_feature_count:
            raise ValueError("Hava durumu bağlamında 6 özellik bulunmalı")

        outfit_scores = {}

        for outfit_code in self.outfit_options:
            action_matrix = self.action_matrices[outfit_code]
            reward_vector = self.reward_vectors[outfit_code]

            expected_reward_weights = numpy.linalg.solve(action_matrix, reward_vector)
            expected_reward = float(context_vector @ expected_reward_weights)

            uncertainty_vector = numpy.linalg.solve(action_matrix, context_vector)
            uncertainty_value = float(context_vector @ uncertainty_vector)

            exploration_bonus = self.exploration_weight * math.sqrt(max(0.0, uncertainty_value))

            outfit_scores[outfit_code] = (expected_reward + exploration_bonus)


        highest_score = max(outfit_scores.values())
        best_outfit_codes = []


        for outfit_code, outfit_score in outfit_scores.items():
            equality_tolerance = 0.000000001
            score_difference = abs(outfit_score-highest_score)
            if score_difference < equality_tolerance:
                best_outfit_codes.append(outfit_code)

        selected_outfit_code = random.choice(best_outfit_codes)

        return selected_outfit_code




    def learn_from_feedback(self, outfit_code, context_vector, reward,):
        if outfit_code not in self.outfit_options:
            raise ValueError("Geri bildirim bilinmeyen bir kıyafet paketi için geldi")

        if len(context_vector) != self.context_feature_count:
            raise ValueError("Geri bildirim bağlamında 6 özellik bulunmalı")

        if reward < -1.0 or reward > 1.0:
            raise ValueError("Geri bildirim puanı -1 ile 1 arasında olmalı")


        self.action_matrices[outfit_code] += numpy.outer(context_vector, context_vector,)
        self.reward_vectors[outfit_code] += (reward * context_vector)