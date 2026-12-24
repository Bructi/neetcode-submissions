class Twitter:
    def __init__(self):
        self.time = 0
        self.tweets = {}
        self.following = {}

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets.setdefault(userId, []).append((self.time, tweetId))
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        import heapq

        users = self.following.get(userId, set()) | {userId}
        heap = []
        for user in users:
            tweets = self.tweets.get(user, [])
            if tweets:
                index = len(tweets) - 1
                timestamp, tweet_id = tweets[index]
                heapq.heappush(heap, (-timestamp, tweet_id, user, index))

        feed = []
        while heap and len(feed) < 10:
            _, tweet_id, user, index = heapq.heappop(heap)
            feed.append(tweet_id)
            if index > 0:
                timestamp, next_tweet_id = self.tweets[user][index - 1]
                heapq.heappush(heap, (-timestamp, next_tweet_id, user, index - 1))
        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following.setdefault(followerId, set()).add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following.get(followerId, set()).discard(followeeId)
