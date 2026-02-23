def bezier(points, t):
    final_points = []

    def calc_point(points, t):        
        while (len(points) > 1):
            new_points = []
            for i in range(len(points) - 1):
                x = (1-t)*points[i][0] + t*points[i+1][0]
                y = (1-t)*points[i][1] + t*points[i+1][1]
                new_points.append((x, y))
            points = new_points
        return round(points[0][0]), round(points[0][1])
    
    for s in range(1, t):
        final_points.append(calc_point(points, s/t))
    return final_points