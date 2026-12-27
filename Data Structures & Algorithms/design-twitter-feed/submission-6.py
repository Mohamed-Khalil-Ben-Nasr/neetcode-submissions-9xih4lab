class Twitter:

    def __init__(self):
        self.userToFollowing = defaultdict(set)
        self.userToTweets = defaultdict(list)
        self.logicalClock = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.userToTweets[userId].append([tweetId, self.logicalClock])
        self.logicalClock -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        following = list(self.userToFollowing[userId])
        following.append(userId)

        minHeap = []
        for user in following:
            if len(self.userToTweets[user]) > 0:
                index = len(self.userToTweets[user]) - 1
                tweetId, time = self.userToTweets[user][index]
                minHeap.append([time, tweetId, user, index-1])
        heapq.heapify(minHeap)

        res = []
        while minHeap and len(res)<10:
            time, tweetId, user, index = heapq.heappop(minHeap)
            res.append(tweetId)
            if index >= 0:
                newTweetId, newTime = self.userToTweets[user][index]
                index -= 1
                heapq.heappush(minHeap, [newTime, newTweetId, user, index])
        
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.userToFollowing[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.userToFollowing[followerId]:
            self.userToFollowing[followerId].remove(followeeId)
