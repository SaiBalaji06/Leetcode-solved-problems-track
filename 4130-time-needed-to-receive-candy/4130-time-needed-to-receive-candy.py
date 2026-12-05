class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        numChildren += 1

        time_cnt = -1

        while True:
            adult_al = 4
            children_al = 8

            if numAdults >= 4:
                numAdults -= 4
                adult_al = 0
            else:
                adult_al -= numAdults
                numAdults = 0
            
            if numChildren >= 8:
                numChildren -= 8
                children_al = 0
            else:
                children_al -= numChildren
                numChildren = 0
            
            if adult_al and numChildren:
                if numChildren >= adult_al:
                    numChildren -= adult_al
                else:
                    adult_al -= numChildren
                    numChildren = 0
            if children_al and numAdults:
                if numAdults >= children_al:
                    numAdults -= children_al
                else:
                    children_al -= numAdults
                    numAdults = 0
            
            time_cnt += 1

            if numChildren == 0:
                return time_cnt * 5











        
        # numChildren += 1

        # time_cnt = -1

        # while numAdults >= 4 and numChildren >= 8:
        #     numAdults -= 4
        #     numChildren -= 8
        #     time_cnt += 1

        # if numChildren == 0:
        #     return time_cnt * 5

        # if numChildren < 12:
        #     time_cnt += 1
        #     return time_cnt * 5

        # c = 12
        # if numAdults < numChildren:
        #     c -= numAdults
        #     numAdults = 0
        #     if numChildren >= c:
        #         numChildren -= c
        #         if numChildren % 12 != 0:
        #             time_cnt += ((numChildren // 12) + 1)
        #         else:
        #             time_cnt += (numChildren // 12)
        #     else:
        #         numChildren = 0
        #     time_cnt += 1
        # else:
        #     c -= numChildren
        #     numChildren = 0
        #     time_cnt += 1

        # return time_cnt * 5
        
        