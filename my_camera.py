import cv2 as cv

import numpy as np
import math

s_chips = 2400

koord = []

def get_marker_center(corners, marker_index):

    corners_array = corners[marker_index][0]

    center_x = np.mean(corners_array[:, 0])
    center_y = np.mean(corners_array[:, 1])

    return int(center_x), int(center_y)

def draw_contours(img, spisok):
    global koord, pts
    result = img.copy()
    koord = []
    
    src_pts = np.array(pts, dtype=np.float32)
    dst_pts = np.array([[0, 0], [8, 0], [8, 5], [0, 5]], dtype=np.float32)
    
    M = cv.getPerspectiveTransform(src_pts, dst_pts)

    for [mask, name] in spisok:
        contours, hierarchy = cv.findContours(mask, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)
        count = 0
        processed_contours = []
        
        for contour in contours:
            area = cv.contourArea(contour)
            if area < 500:
                continue
            n = round(area / 1500)

            if n > 1:
                x, y, w, h = cv.boundingRect(contour)
                cell_w = pixels_ae
                cell_h = pixels_08
                cols, rows = max(1, round(w / cell_w)), max(1, round(h / cell_h))

                for r in range(rows):
                    for c in range(cols):
                        sx = int(x + c * cell_w)
                        sy = int(y + r * cell_h)
                        ex = int(sx + cell_w)
                        ey = int(sy + cell_h)
                        
                        roi = mask[sy:ey, sx:ex]
                        
                        if cv.countNonZero(roi) > 100: 
                            rect_contour = np.array([
                                [[sx, sy]], [[ex, sy]], [[ex, ey]], [[sx, ey]]], dtype=np.int32)
                            processed_contours.append(rect_contour)
            else:
                processed_contours.append(contour)

        for contour in processed_contours:
            x, y, w, h = cv.boundingRect(contour)
            center = [x + w / 2, y + h / 2]
            count += 1

            pt = np.array([[[center[0], center[1]]]], dtype=np.float32)
            transformed = cv.perspectiveTransform(pt, M)

            col_idx = int(round(transformed[0][0][0]))
            row_idx_from_top = int(round(transformed[0][0][1]))
            
            x1 = col_idx
            y1 = chr(ord('А') + (5 - row_idx_from_top)) 
            
            koord.append((x1, y1, name))   
            
            cv.rectangle(result, (x, y), (x + w - 1, y + h - 1), (0, 200, 255), 3)
            cv.putText(result, f'{name}{count}:\n{y1}{x1}', (x, max(20, y - 10)),
                                cv.FONT_HERSHEY_SIMPLEX, 0.6, (20, 20, 20), 2, cv.LINE_AA)
    
    return result

def z2():
    global koord

    if (len(koord) == 2):
        s = sorted(koord)
        f0 = s[0][0] == s[1][0]
        f1 = s[0][1] == s[1][1]
        return (s[0][0] + (not f0), chr(ord(s[0][1]) + (not f1)))
    else:
        return -1
def z3():
    global koord

    if (len(koord) == 4):
        ans = []
        s = sorted(koord, key = lambda x : (x[2], x[0], x[1]))
        if (s[0][2] != 'green'):
            g1 = s[1]
            g2 = s[2]
            g3 = s[3]
            a = s[0]
        else:
            g1 = s[0]
            g2 = s[1]
            g3 = s[2]
            a = s[3]
        last = 0
        f = (g1[0] != a[0])
        if (f):
            last = chr(last + ord('А'))
        if (g1[not f] != g2[not f]):
            while not((g1[not f], last) != (a[not f], a[f]) and (g1[not f], last) != (g3[not f], g3[f]) and last != g1[f]):
                if (f):
                    last = chr(ord(last) + 1)
                else:
                    last += 1
            ans.append([g2[not f], g2[f], '->', g1[not f], last])
            if (f):
                last = chr(ord(last) + 1)
            else:
                last += 1
        if (g1[not f] != g3[not f]):
            while not((g1[not f], last) != (a[not f], a[f]) and (g1[not f], last) != (g2[not f], g2[f]) and last != g1[f]):
                if (f):
                    last = chr(ord(last) + 1)
                else:
                    last += 1
            ans.append([g3[not f], g3[f], '->', g1[not f], last])
        return ans
    else:
        return -1

dictionary = cv.aruco.getPredefinedDictionary(cv.aruco.DICT_4X4_50)
parameters = cv.aruco.DetectorParameters()
detector = cv.aruco.ArucoDetector(dictionary, parameters)

camera = 1
cap = cv.VideoCapture(camera)

if not cap.isOpened():
    print('Камера не открылась. Проверь доступ к камере или измени camera на 1.')

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        print('Не удалось получить кадр.')
        break

    #arcuo
    corners, ids, rejected = detector.detectMarkers(frame)
    if ids is not None:
        cv.aruco.drawDetectedMarkers(frame, corners, ids)

        if (len(corners) >= 3):
            corners_array = corners[2][0]
            center_marker_29 = [np.mean(corners_array[:, 0]), np.mean(corners_array[:, 1])]

            corners_array = corners[0][0]
            center_marker_28 = [np.mean(corners_array[:, 0]), np.mean(corners_array[:, 1])]

            corners_array = corners[1][0]
            center_marker_27 = [np.mean(corners_array[:, 0]), np.mean(corners_array[:, 1])]

            pixels_08 = abs(center_marker_29[1] - center_marker_27[1]) // 6
            pixels_ae = abs(center_marker_29[0] - center_marker_27[0]) // 9

            pt_tr = [center_marker_29[0] - pixels_08, center_marker_29[1]]
            pt_br = [center_marker_28[0], center_marker_28[1] - pixels_08]
            pt_bl = [center_marker_27[0], - pixels_08 + center_marker_27[1]]

            dX = 2 * (pt_br[0] - pt_tr[0])
            dY = pt_br[1] - pt_tr[1]
            
            pt_tl = (int(pt_bl[0] + dX), int(pt_bl[1] - dY))
            
                    
            cv.circle(frame, (int(pt_bl[0]), int(pt_bl[1])), 8, (0, 0, 255), -1)
            cv.circle(frame, (int(pt_br[0]), int(pt_br[1])), 8, (0, 0, 255), -1)
            cv.circle(frame, (int(pt_tr[0]), int(pt_tr[1])), 8, (0, 0, 255), -1)
            cv.circle(frame, pt_tl, 8, (0, 0, 255), -1)
            
            pts = np.array([pt_tl, pt_tr, pt_br, pt_bl], np.int32)
            
            field_mask = np.zeros(frame.shape[:2], dtype=np.uint8)
            cv.fillPoly(field_mask, [pts], 255)
            field_mask = cv.dilate(field_mask, np.ones((25, 25), np.uint8), iterations=1)
                    
            pixels_08_2 = abs(pts[0][1] - pts[-1][1]) // 5
            pixels_ae_2 = abs(pts[0][0] - pts[1][0]) // 8
            
            #print(*center_marker_29, *center_marker_27, pixels_ae, pixels_08, pixels_ae_2, pixels_08_2)
    
    cv.imshow('ArUco', frame)
    #colors
    hsv = cv.cvtColor(frame, cv.COLOR_BGR2HSV)
    mask_blue = cv.inRange(hsv, (100, 100, 50), (150, 255, 255)) #blue
    mask_cyan = cv.inRange(hsv, (80, 50, 80), (105, 255, 255)) #light blue
    mask_purple = cv.inRange(hsv, (125, 30, 30), (170, 255, 255)) #purple
    mask_yellow = cv.inRange(hsv, (20, 100, 100), (35, 255, 255)) #yellow
    mask_orange = cv.inRange(hsv, (10, 150, 180), (25, 255, 255)) #orange
    mask_red1 = cv.inRange(hsv, (0, 100, 50), (10, 255, 255))
    mask_red2 = cv.inRange(hsv, (170, 100, 50), (179, 255, 255))
    mask_red = cv.bitwise_or(mask_red1, mask_red2) #red
    mask_green = cv.inRange(hsv, (40, 80, 60), (85, 255, 255)) #green
    mask_black = cv.erode(cv.inRange(hsv, (0, 0, 0), (255, 100, 100)), np.ones((5, 5), np.uint8), iterations = 2) #black
    
    #Пиксель попадает в маску, если 40 ≤ H ≤ 85, 80 ≤ S ≤ 255 и 60 ≤ V ≤ 255. Порог S убирает серый фон, порог V — слишком темные области.
    
    cv.imshow('mask_red', mask_red)
    cv.imshow('mask_yellow', mask_yellow)
    #cv.imshow('mask_blue', mask_blue)
    cv.imshow('mask_cyan', mask_cyan)
    #cv.imshow('mask_purple', mask_purple)
    cv.imshow('mask_green', mask_green)
    #cv.imshow('mask_black', mask_black)
    #cv.imshow('mask_orange', mask_orange)

    if ids is not None and len(corners) >= 3 and 1 <= pixels_ae <= 500 and 1 <= pixels_08 <= 500 and 1 <= pixels_ae_2 <= 500 and 1 <= pixels_08_2 <= 500:
        '''mask_white = cv.inRange(hsv, (0, 0, 150), (180, 60, 255))
        mask_not_white = cv.bitwise_not(mask_white)
        #all_chips = mask_not_white
        all_chips = mask_blue | mask_red | mask_green | mask_yellow | mask_purple | mask_orange | mask_cyan
        all_chips = cv.bitwise_or(all_chips, cv.inRange(hsv, (0, 0, 0), (180, 255, 80)))
        mask_squares = np.zeros(frame.shape[:2], dtype=np.uint8)
        contours, _ = cv.findContours(all_chips, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)
        for c in contours:
            area = cv.contourArea(c)
            print(area)
            if 1 < area < 3000: 
                M = cv.moments(c)
                if M["m00"] != 0:
                    cx = int(M["m10"] / M["m00"])
                    cy = int(M["m01"] / M["m00"])
                    r = int(pixels_ae / 1.8)
                    cv.rectangle(mask_squares, (cx - r, cy - r), (cx + r, cy + r), 255, -1)
        to_subtract = cv.bitwise_or(mask_not_white, mask_squares)
        mask_white_diff = cv.bitwise_and(mask_white, cv.bitwise_not(to_subtract))
        mask_white_chips = cv.erode(cv.bitwise_and(mask_white_diff, field_mask),
                         np.ones((5, 5), np.uint8), iterations = 1)

        cv.imshow('Debug - field', field_mask)
        cv.imshow('Debug - white chips', mask_white_chips)
        cv.imshow('Debug - squares', mask_squares)'''
        '''mask_white = cv.inRange(hsv, (0, 0, 150), (180, 60, 255))
        mask_white = cv.bitwise_and(mask_white, field_mask)

        mask_dark = cv.inRange(hsv, (0, 0, 0), (180, 255, 100))
        
        all_chips = mask_blue | mask_red | mask_green | mask_yellow | mask_purple | mask_orange | mask_cyan
        all_chips = cv.bitwise_or(all_chips, mask_dark)
        all_chips = cv.bitwise_and(all_chips, field_mask)
        
        mask_squares = np.zeros(frame.shape[:2], dtype=np.uint8)
        cnts_sq, _ = cv.findContours(all_chips, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)
        
        for c in cnts_sq:
            if cv.contourArea(c) > 1:
                M = cv.moments(c)
                if M["m00"] != 0:
                    cx = int(M["m10"] / M["m00"])
                    cy = int(M["m01"] / M["m00"])
                    rx = int(pixels_ae * 0.65) 
                    ry = int(pixels_08 * 0.65)
                    cv.rectangle(mask_squares, (cx - rx, cy - ry), (cx + rx, cy + ry), 255, -1)
                    
        mask_white_diff = cv.bitwise_and(mask_white, cv.bitwise_not(mask_squares))
        mask_white_chips = mask_white_diff
        
        cv.imshow('mask_white_chips', mask_white_chips)'''
        '''mask_black_raw = cv.inRange(hsv, (0, 0, 0), (180, 255, 80))
        mask_only_dots = np.zeros(frame.shape[:2], dtype=np.uint8)
        
        contours_black, _ = cv.findContours(mask_black_raw, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)
        for c in contours_black:
            area = cv.contourArea(c)
            if 1 < area < 300:
                cv.drawContours(mask_only_dots, [c], -1, 255, -1)
        kernel_size = int(pixels_ae * 0.8) 
        kernel = cv.getStructuringElement(cv.MORPH_ELLIPSE, (kernel_size, kernel_size))
        mask_empty_cells = cv.dilate(mask_only_dots, kernel, iterations=1)
        mask_white = cv.inRange(hsv, (0, 0, 150), (180, 60, 255))
        mask_white = cv.bitwise_and(mask_white, field_mask)
        mask_white_chips = np.zeros(frame.shape[:2], dtype=np.uint8)

        src_pts = np.array(pts, dtype=np.float32)
        dst_pts = np.array([[0, 0], [8, 0], [8, 5], [0, 5]], dtype=np.float32)
        M_inv = cv.getPerspectiveTransform(dst_pts, src_pts)

        for col in range(9):
            for row in range(6):
                pt_logical = np.array([[[col + 0.5, row + 0.5]]], dtype=np.float32)
                pt_pixel = cv.perspectiveTransform(pt_logical, M_inv)
                cx = int(pt_pixel[0][0][0])
                cy = int(pt_pixel[0][0][1])
                
                if 5 <= cx < frame.shape[1]-5 and 5 <= cy < frame.shape[0]-5:
                    # Если в центре клетки НЕТ раздутой лунки (mask_empty_cells == 0)
                    if mask_empty_cells[cy, cx] == 0:
                        if mask_white[cy, cx] > 0:
                            cv.circle(mask_white_chips, (cx, cy), int(pixels_ae / 2.2), 255, -1)

        cv.imshow('Debug - mask_only_dots', mask_only_dots)
        cv.imshow('Debug - mask_empty_cells', mask_empty_cells)
        cv.imshow('Debug - mask_white_chips', mask_white_chips)'''

        contours = draw_contours(frame, [[mask_green, "green"], [mask_red, "red"], [mask_blue, "blue"], [mask_yellow, "yellow"]])
        cv.imshow('contours', contours)

        print("координаты фишек:", *koord, "3 задание", z3())

    key = cv.waitKey(1) & 0xFF
    if key == ord('q') or key == 27:
        break

cap.release()
cv.destroyAllWindows()