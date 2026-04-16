/**
 * @file servo.c
 * @brief Rudder servo control implementation.
 */

#include "servo.h"

#include "config.h"

static float Servo_ClampAngle(float angle_deg)
{
    if (angle_deg < SERVO_MIN_ANGLE_DEG)
    {
        return SERVO_MIN_ANGLE_DEG;
    }
    if (angle_deg > SERVO_MAX_ANGLE_DEG)
    {
        return SERVO_MAX_ANGLE_DEG;
    }
    return angle_deg;
}

static uint16_t Servo_AngleToPulseUs(const Servo_Handle_t *servo, float angle_deg)
{
    float normalized;
    float pulse;

    normalized = (angle_deg - SERVO_MIN_ANGLE_DEG) / (SERVO_MAX_ANGLE_DEG - SERVO_MIN_ANGLE_DEG);
    pulse = (float)servo->min_pulse_us + normalized * (float)(servo->max_pulse_us - servo->min_pulse_us);

    return (uint16_t)pulse;
}

HAL_StatusTypeDef Servo_Init(Servo_Handle_t *servo)
{
    if ((servo == NULL) || (servo->htim_pwm == NULL))
    {
        return HAL_ERROR;
    }

    if (HAL_TIM_PWM_Start(servo->htim_pwm, servo->pwm_channel) != HAL_OK)
    {
        return HAL_ERROR;
    }

    Servo_Center(servo);
    return HAL_OK;
}

void Servo_SetAngle(Servo_Handle_t *servo, float angle_deg)
{
    float clamped_angle;
    uint16_t pulse_us;
    uint32_t arr;
    uint32_t compare;

    if ((servo == NULL) || (servo->htim_pwm == NULL) || (servo->period_us == 0U))
    {
        return;
    }

    clamped_angle = Servo_ClampAngle(angle_deg);
    pulse_us = Servo_AngleToPulseUs(servo, clamped_angle);

    /* Convert pulse width to PWM compare value. */
    arr = __HAL_TIM_GET_AUTORELOAD(servo->htim_pwm);
    compare = ((arr + 1U) * (uint32_t)pulse_us) / (uint32_t)servo->period_us;

    __HAL_TIM_SET_COMPARE(servo->htim_pwm, servo->pwm_channel, compare);
    servo->current_angle_deg = clamped_angle;
}

void Servo_Center(Servo_Handle_t *servo)
{
    Servo_SetAngle(servo, SERVO_CENTER_ANGLE_DEG);
}

float Servo_GetCurrentAngle(const Servo_Handle_t *servo)
{
    if (servo == NULL)
    {
        return 0.0f;
    }

    return servo->current_angle_deg;
}

void Servo_TestSweep(Servo_Handle_t *servo, float left_deg, float right_deg)
{
#if (TEST_ENABLE_HELPERS == 1U)
    /* Basic left-right-center movement test. */
    Servo_SetAngle(servo, left_deg);
    HAL_Delay(SERVO_SETTLE_TIME_MS);

    Servo_SetAngle(servo, right_deg);
    HAL_Delay(SERVO_SETTLE_TIME_MS);

    Servo_Center(servo);
    HAL_Delay(SERVO_SETTLE_TIME_MS);
#else
    (void)servo;
    (void)left_deg;
    (void)right_deg;
#endif
}
