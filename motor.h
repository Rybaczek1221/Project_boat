/**
 * @file motor.h
 * @brief DC motor control interface using PWM + H-bridge direction pins.
 */

#ifndef MOTOR_H
#define MOTOR_H

#ifdef __cplusplus
extern "C" {
#endif

#include "stm32l4xx_hal.h"
#include <stdint.h>

typedef enum
{
    MOTOR_DIRECTION_STOP = 0,
    MOTOR_DIRECTION_FORWARD,
    MOTOR_DIRECTION_REVERSE
} Motor_Direction_t;

typedef struct
{
    TIM_HandleTypeDef *htim_pwm;
    uint32_t pwm_channel;

    GPIO_TypeDef *in1_port;
    uint16_t in1_pin;
    GPIO_TypeDef *in2_port;
    uint16_t in2_pin;

    uint8_t current_speed_percent;
    Motor_Direction_t current_direction;
} Motor_Handle_t;

HAL_StatusTypeDef Motor_Init(Motor_Handle_t *motor);
void Motor_SetDirection(Motor_Handle_t *motor, Motor_Direction_t direction);
void Motor_SetSpeedPercent(Motor_Handle_t *motor, uint8_t speed_percent);
void Motor_Drive(Motor_Handle_t *motor, Motor_Direction_t direction, uint8_t speed_percent);
void Motor_Stop(Motor_Handle_t *motor);

void Motor_TestRamp(Motor_Handle_t *motor);

#ifdef __cplusplus
}
#endif

#endif /* MOTOR_H */
