/**
 * @file motor.c
 * @brief DC motor control implementation using STM32 HAL.
 */

#include "motor.h"

#include "config.h"

static uint8_t Motor_ClampSpeed(uint8_t speed_percent)
{
    if (speed_percent > MOTOR_MAX_SPEED_PERCENT)
    {
        return MOTOR_MAX_SPEED_PERCENT;
    }
    return speed_percent;
}

HAL_StatusTypeDef Motor_Init(Motor_Handle_t *motor)
{
    if ((motor == NULL) || (motor->htim_pwm == NULL))
    {
        return HAL_ERROR;
    }

    if (HAL_TIM_PWM_Start(motor->htim_pwm, motor->pwm_channel) != HAL_OK)
    {
        return HAL_ERROR;
    }

    Motor_Stop(motor);
    return HAL_OK;
}

void Motor_SetDirection(Motor_Handle_t *motor, Motor_Direction_t direction)
{
    if (motor == NULL)
    {
        return;
    }

    /* H-bridge direction control. */
    switch (direction)
    {
        case MOTOR_DIRECTION_FORWARD:
            HAL_GPIO_WritePin(motor->in1_port, motor->in1_pin, GPIO_PIN_SET);
            HAL_GPIO_WritePin(motor->in2_port, motor->in2_pin, GPIO_PIN_RESET);
            break;

        case MOTOR_DIRECTION_REVERSE:
            HAL_GPIO_WritePin(motor->in1_port, motor->in1_pin, GPIO_PIN_RESET);
            HAL_GPIO_WritePin(motor->in2_port, motor->in2_pin, GPIO_PIN_SET);
            break;

        case MOTOR_DIRECTION_STOP:
        default:
            HAL_GPIO_WritePin(motor->in1_port, motor->in1_pin, GPIO_PIN_RESET);
            HAL_GPIO_WritePin(motor->in2_port, motor->in2_pin, GPIO_PIN_RESET);
            break;
    }

    motor->current_direction = direction;
}

void Motor_SetSpeedPercent(Motor_Handle_t *motor, uint8_t speed_percent)
{
    uint32_t arr;
    uint32_t compare;
    uint8_t clamped;

    if ((motor == NULL) || (motor->htim_pwm == NULL))
    {
        return;
    }

    clamped = Motor_ClampSpeed(speed_percent);
    arr = __HAL_TIM_GET_AUTORELOAD(motor->htim_pwm);
    compare = ((arr + 1U) * (uint32_t)clamped) / 100U;

    __HAL_TIM_SET_COMPARE(motor->htim_pwm, motor->pwm_channel, compare);

    motor->current_speed_percent = clamped;
}

void Motor_Drive(Motor_Handle_t *motor, Motor_Direction_t direction, uint8_t speed_percent)
{
    Motor_SetDirection(motor, direction);
    Motor_SetSpeedPercent(motor, speed_percent);
}

void Motor_Stop(Motor_Handle_t *motor)
{
    Motor_SetSpeedPercent(motor, 0U);
    Motor_SetDirection(motor, MOTOR_DIRECTION_STOP);
}

void Motor_TestRamp(Motor_Handle_t *motor)
{
    uint8_t speed;

#if (TEST_ENABLE_HELPERS == 1U)
    /* Simple speed ramp test. */
    Motor_SetDirection(motor, MOTOR_DIRECTION_FORWARD);

    for (speed = 0U; speed <= MOTOR_MAX_SPEED_PERCENT; speed += TEST_MOTOR_RAMP_STEP_PERCENT)
    {
        Motor_SetSpeedPercent(motor, speed);
        HAL_Delay(TEST_MOTOR_RAMP_STEP_DELAY_MS);
    }

    for (speed = MOTOR_MAX_SPEED_PERCENT; speed > 0U; speed -= TEST_MOTOR_RAMP_STEP_PERCENT)
    {
        Motor_SetSpeedPercent(motor, speed);
        HAL_Delay(TEST_MOTOR_RAMP_STEP_DELAY_MS);
    }
#endif

    Motor_Stop(motor);
}
