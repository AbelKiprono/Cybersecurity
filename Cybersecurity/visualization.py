# Bar chart for the distribution of anomalies
anomaly_counts = dataset['Anomaly'].value_counts()
anomaly_counts.plot(kind='bar')
plt.title('Distribution of Anomalies')
plt.xlabel('Anomaly')
plt.ylabel('Count')
plt.show()
