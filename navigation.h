/**
 * @file navigation.h
 * @brief Obstacle avoidance logic for autonomous boat.
 */

#ifndef NAVIGATION_H
#define NAVIGATION_H

#ifdef __cplusplus
extern "C" {
#endif

#include "sensor.h"
#include "motor.h"
#include "servo.h"

typedef enum
{
    NAV_DIRECTION_CENTER = 0,
    NAV_DIRECTION_LEFT,
    NAV_DIRECTION_RIGHT
} Navigation_Direction_t;

typedef struct
{
    Sensor_Handle_t *sensor;
    Motor_Handle_t *motor;
    Servo_Handle_t *servo;

    float last_front_distance_cm;
    float last_left_distance_cm;
    float last_right_distance_cm;
} Navigation_Handle_t;

void Navigation_Init(Navigation_Handle_t *nav,
                     Sensor_Handle_t *sensor,
                     Motor_Handle_t *motor,
                     Servo_Handle_t *servo);
void Navigation_Update(Navigation_Handle_t *nav);
Navigation_Direction_t Navigation_ScanBestDirection(Navigation_Handle_t *nav);
void Navigation_ApplyDirection(Navigation_Handle_t *nav, Navigation_Direction_t direction);

void Navigation_TestSingleCycle(Navigation_Handle_t *nav);

#ifdef __cplusplus
}
#endif

#endif /* NAVIGATION_H */
