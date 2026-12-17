"""Use with a running local server or docker compose up --build."""

import os

import httpx

if __name__ == "__main__":
    headers = {"X-Lab-Token": os.getenv("LAB_TOKEN", "")}
    with httpx.Client(
        base_url="http://127.0.0.1:8000", headers=headers, trust_env=False, timeout=180
    ) as api:
        print(api.get("/health").raise_for_status().json())
        run = (
            api.post("/runs", json={"question": "Eligibility?"})
            .raise_for_status()
            .json()
        )
        print("Saved draft", run["draft"])
        print("Run ID", run["id"])
        if (
            run["status"] == "pending"
            and input("Type approve to confirm > ") == "approve"
        ):
            path = "/runs/" + run["id"] + "/review"
            reviewed = (
                api.post(path, json={"action": "approve"}).raise_for_status().json()
            )
            print("Final", reviewed["final"])
        print(api.get("/metrics").raise_for_status().json())
