import matplotlib.pyplot as plt

# Data for the bar chart
parties = ['PDP', 'APC', 'LP', 'ADC', 'SDP']
votes = [10, 15, 7, 5, 9]

# Create the bar chart
plt.bar(parties, votes)

# Add title and labels
plt.title("PRESIDENTIAL ELECTION")
plt.xlabel("PARTY")
plt.ylabel("VOTE")

# Display the chart
plt.show()