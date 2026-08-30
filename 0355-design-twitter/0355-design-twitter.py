from typing import List
import heapq
class Twitter:

    def __init__(self):
        self.time = 0
        self.tweets = {}      # userId -> list of (time, tweetId)
        self.followees = {}   # userId -> set of followees

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1

        if userId not in self.tweets:
            self.tweets[userId] = []

        self.tweets[userId].append((self.time, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:

        # User should always see their own tweets
        users = set()

        users.add(userId)

        # Add everyone this user follows
        if userId in self.followees:
            users.update(self.followees[userId])

        # Max heap using negative timestamp
        heap = []

        for user in users:

            if user not in self.tweets:
                continue

            tweets = self.tweets[user]

            # Start with user's most recent tweet
            index = len(tweets) - 1

            time, tweetId = tweets[index]

            heapq.heappush(
                heap,
                (-time, tweetId, user, index)
            )

        result = []

        while heap and len(result) < 10:

            neg_time, tweetId, user, index = heapq.heappop(heap)

            result.append(tweetId)

            # Get the next older tweet from this same user
            index -= 1

            if index >= 0:

                time, tweetId = self.tweets[user][index]

                heapq.heappush(
                    heap,
                    (-time, tweetId, user, index)
                )

        return result

    def follow(self, followerId: int, followeeId: int) -> None:

        if followerId not in self.followees:
            self.followees[followerId] = set()

        self.followees[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:

        if followerId in self.followees:
            self.followees[followerId].discard(followeeId)   


# Your Twitter object will be instantiated and called as such:
# obj = Twitter()
# obj.postTweet(userId,tweetId)
# param_2 = obj.getNewsFeed(userId)
# obj.follow(followerId,followeeId)
# obj.unfollow(followerId,followeeId)