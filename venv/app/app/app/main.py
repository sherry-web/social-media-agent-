from agent import SocialMediaAgent

def run():
    print("\nACDS Social Media AI Agent\n")

    agent = SocialMediaAgent()

    topic = input("Enter topic: ")
    platform = input("Platform (instagram/tiktok/facebook): ")

    result = agent.generate_post(topic, platform)

    print("\n--- OUTPUT ---\n")
    print(result)

if __name__ == "__main__":
    run()