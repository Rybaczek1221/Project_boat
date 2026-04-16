/**
 * @file sensor.h
 * @brief HC-SR04 distance sensor interface for STM32 HAL.
 */

#ifndef SENSOR_H
#define SENSOR_H

#ifdef __cplusplus
extern "C" {
#endif

#include "stm32l4xx_hal.h"
#include <stdint.h>

typedef struct
{
    GPIO_TypeDef *trig_port;
    uint16_t trig_pin;
    GPIO_TypeDef *echo_port;
    uint16_t echo_pin;
    TIM_HandleTypeDef *htim_us;
} Sensor_Handle_t;

HAL_StatusTypeDef Sensor_Init(Sensor_Handle_t *sensor);
float Sensor_ReadDistanceCm(Sensor_Handle_t *sensor);
float Sensor_ReadDistanceFilteredCm(Sensor_Handle_t *sensor, uint8_t samples);
uint8_t Sensor_IsObstacleDetected(Sensor_Handle_t *sensor, float threshold_cm);

void Sensor_TestBurst(Sensor_Handle_t *sensor, uint8_t samples, float *out_avg_cm);

#ifdef __cplusplus
}
#endif

#endif /* SENSOR_H */
