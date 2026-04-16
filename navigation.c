/**
 * @file navigation.c
 * @brief Autonomous obstacle avoidance algorithm implementation.
 */

#include "navigation.h"

#include "config.h"

static float Navigation_ReadFrontDistance(Navigation_Handle_t *nav)
{
    float distance = Sensor_ReadDistanceFilteredCm(nav->sensor, SENSOR_SAMPLE_COUNT);
    nav->last_front_distance_cm = distance;
    return distance;
}

void Navigation_Init(Navigation_Handle_t *nav,
                     Sensor_Handle_t *sensor,
                     Motor_Handle_t *motor,
                     Servo_Handle_t *servo)
{
    if (nav == NULL)
    {
        return;
    }

    nav->sensor = sensor;
    nav->motor = motor;
    nav->servo = servo;

    nav->last_front_distance_cm = -1.0f;
    nav->last_left_distance_cm = -1.0f;
    nav->last_right_distance_cm = -1.0f;
}

Navigation_Direction_t Navigation_ScanBestDirection(Navigation_Handle_t *nav)
{
    float left_distance;
    float right_distance;

    if (nav == NULL)
    {
        return NAV_DIRECTION_CENTER;
    }

    /* Scan left and right after stopping. */
    Motor_Stop(nav->motor);

    Servo_SetAngle(nav->servo, SERVO_LEFT_SCAN_ANGLE_DEG);
    HAL_Delay(SERVO_SETTLE_TIME_MS);
    left_distance = Sensor_ReadDistanceFilteredCm(nav->sensor, SENSOR_SAMPLE_COUNT);
    nav->last_left_distance_cm = left_distance;

    Servo_SetAngle(nav->servo, SERVO_RIGHT_SCAN_ANGLE_DEG);
    HAL_Delay(SERVO_SETTLE_TIME_MS);
    right_distance = Sensor_ReadDistanceFilteredCm(nav->sensor, SENSOR_SAMPLE_COUNT);
    nav->last_right_distance_cm = right_distance;

    if ((left_distance < 0.0f) && (right_distance < 0.0f))
    {
        return NAV_DIRECTION_CENTER;
    }

    if (left_distance >= right_distance)
    {
        return NAV_DIRECTION_LEFT;
    }

    return NAV_DIRECTION_RIGHT;
}

void Navigation_ApplyDirection(Navigation_Handle_t *nav, Navigation_Direction_t direction)
{
    if (nav == NULL)
    {
        return;
    }

    /* Apply selected direction and continue moving. */
    switch (direction)
    {
        case NAV_DIRECTION_LEFT:
            Servo_SetAngle(nav->servo, SERVO_LEFT_SCAN_ANGLE_DEG);
            break;

        case NAV_DIRECTION_RIGHT:
            Servo_SetAngle(nav->servo, SERVO_RIGHT_SCAN_ANGLE_DEG);
            break;

        case NAV_DIRECTION_CENTER:
        default:
            Servo_Center(nav->servo);
            break;
    }

    Motor_Drive(nav->motor, MOTOR_DIRECTION_FORWARD, MOTOR_CRUISE_SPEED_PERCENT);
}

void Navigation_Update(Navigation_Handle_t *nav)
{
    float front_distance;
    Navigation_Direction_t best_direction;

    if (nav == NULL)
    {
        return;
    }

    front_distance = Navigation_ReadFrontDistance(nav);

    /* Main obstacle avoidance logic. */
    if (front_distance > NAV_SAFE_DISTANCE_CM)
    {
        Servo_Center(nav->servo);
        Motor_Drive(nav->motor, MOTOR_DIRECTION_FORWARD, MOTOR_CRUISE_SPEED_PERCENT);
        return;
    }

    /* Front obstacle detected or invalid reading in close range path. */
    Motor_Stop(nav->motor);

    if ((front_distance > 0.0f) && (front_distance <= NAV_CRITICAL_DISTANCE_CM))
    {
        /* Optional behavior: additional wait can help in noisy waters. */
        HAL_Delay(100U);
    }

    best_direction = Navigation_ScanBestDirection(nav);
    Navigation_ApplyDirection(nav, best_direction);
}

void Navigation_TestSingleCycle(Navigation_Handle_t *nav)
{
#if (TEST_ENABLE_HELPERS == 1U)
    Navigation_Update(nav);
#else
    (void)nav;
#endif
}
