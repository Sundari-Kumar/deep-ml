def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    # Your code here
    means=[]
    n_features=len(vectors)
    n=len(vectors[0])
    for i in range(n_features):
        total=0
        for j in range(n):
            total+=vectors[i][j]
        mean=total/n
        means.append(mean)
    cov_matrix=[]
    for i in range(n_features):
        row=[]
        for j in range(n_features):
            total=0
            for k in range(n):
                A=vectors[i][k]-means[i]
                B=vectors[j][k]-means[j]
                total+=A*B
            row.append(total/(n-1))
        cov_matrix.append(row)
    return cov_matrix