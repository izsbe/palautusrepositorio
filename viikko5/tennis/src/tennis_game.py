LOVE = 0
FIFTEEN = 1
THIRTY = 2
FORTY = 3
GAME = 4

class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.m_score1 = 0
        self.m_score2 = 0


    def won_point(self, player_name):
        if player_name == self.player1_name:
            self.m_score1 = self.m_score1 + 1
        else:
            self.m_score2 = self.m_score2 + 1


    def draw_score(self):
        if self.m_score1 == LOVE:
            return "Love-All"
        if self.m_score1 == FIFTEEN:
            return "Fifteen-All"
        if self.m_score1 == THIRTY:
            return "Thirty-All"
        return "Deuce"


    def advantage_or_win(self):
        score_diff = self.m_score1 - self.m_score2

        if score_diff == 1:
            return "Advantage player1"
        if score_diff == -1:
            return "Advantage player2"
        if score_diff >= 2:
            return "Win for player1"
        return "Win for player2"


    def normal_score(self):
        scoring = {LOVE: "Love", FIFTEEN: "Fifteen", THIRTY: "Thirty", FORTY: "Forty"}

        return "-".join((scoring[self.m_score1], scoring[self.m_score2]))


    def get_score(self):
        if self.m_score1 == self.m_score2:
            return self.draw_score()

        if self.m_score1 >= GAME or self.m_score2 >= GAME:
            return self.advantage_or_win()

        return self.normal_score()
