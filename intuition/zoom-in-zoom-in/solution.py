def lerp(p,q,t):
    return p + t * (q - p)


def between(square, fx, fy):
    # square: the 4 old pixels around the new one (a 2x2 numpy array): square[0] the top two, square[1] the bottom two
    # fx: how far across the new pixel sits, 0 at the left pixels to 1 at the right ones
    # fy: how far down it sits, 0 at the top pixels to 1 at the bottom ones
    # return the new pixel's brightness
    b_tl = square[0][0]
    b_tr = square[0][1]
    b_bl = square[1][0]
    b_br= square[1][1]

    top = lerp(b_tl,b_tr,fx)
    bottom = lerp(b_bl,b_br,fx)
    return lerp(top,bottom,fy)
    





    
